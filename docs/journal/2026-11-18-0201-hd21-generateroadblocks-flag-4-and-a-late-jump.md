# 2026-11-18: hd21, GenerateRoadBlocks (4629e0): flag 4 needs a try, and a late jump gives the layout (notes only)

**Done:** worked on `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54) from the compiler side, with hd18's hooked C2 extended
in scratch (`scratchpad/hd21/c2/hook.py`). The hooks:
- log the function's `+84h`, its symbol's `+20h` and `+64h` at every site, plus four new sites, the loop-pass calls
  (`10768824`, `1070d0ea`, `1071c41d`, `1078168f`);
- set or clear those bits for the target function only (`HD21_ORAT`/`HD21_CLRAT`/`HD21_OR84`/`HD21_OR20`);
- log each loop flagged 4;
- in J mode, rewrite a probe just before the late layout pass (`HD21_JAT`, `HD21_L1`, `HD21_L2`, `HD21_KEEPMOV`).

I read the writers of the three flag-4 inputs in a linear disassembly of C2.DLL, and ran 27 toy constructs through the
logging C2.

**Learned** (docs/symptoms/2026-11-18-0201-*):
- **Flag 4 needs a try.** The function's `+84h` bit 40000h is the symbol's `+64h` bit 200h, which only `try`/`catch`
  sets. The symbol's `+20h` bit 1000h is set only by SEH. The block `+0A8h` counter only counts try-region ops. A try
  that's optimised away loses the bit before the first loop pass, and it leaves null unwind-map entries. A kept try gives
  an EBP frame. The original has neither: maxState 2, no try blocks, an ESP frame.
- Flag 4 forced on at the first two loop passes unoptimises every loop (12 of 49 pair). At the third pass alone it changes
  nothing. Exit edges from the Width arm to the store, with the bit set over the loop passes, also change nothing.
- **The late pass does give the layout.** I put one `jmp STORE` right after the Width arm's own `jmp INC`, just before
  `10761e35`, with the arm's `mov ebp, ListNode` kept. The original's 49 blocks then come out in order, 0x959 bytes, 6
  bytes off with relocations masked. The 6 are an ebx/ebp swap in the Width arm that the probe's early edge causes; the
  draft has those registers right. So the draft's code is the original's apart from one jump J. J must exist when
  `10761e35` runs and not before register allocation. hd11 and hd14 both pointed at a J like this.

**Decided:** notes only. The draft's comment block gets the summary.

**Next:** find what creates J between register allocation and the late pass. That's `order regs` (`1075632d(0)`) or the
second jump optimiser with cross-jumping (`1075632d(1)`, `10755fcc`). J is a bare `jmp` to the store after the Width
arm's `jmp` to the increment, and the late pass deletes it. A tail merge that leaves a `jmp STORE` in that place would
need a copy of the store (or of the store and script road block) ending the Width arm's path, which the source doesn't
have. The hooks can log every jump that `1075632d` inserts, to check whether any source form makes one there. Another
way to see J is the hooked C2's J mode with a probe that doesn't perturb register allocation, for example one added at
site 6.
