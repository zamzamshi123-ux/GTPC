# A loop the loop pass leaves alone needs a try, and one jump added before the late pass gives 4629e0's layout

Family: flow

**Symptom:** you want cl 13's loop pass (`1070ce76`) to skip a loop, so that a block that only leaves the loop stays in
its span (flag 4, docs/symptoms/2026-11-17-2202-*). Or you want to know whether a block's place could come from a jump
that existed only for the late layout pass (`10761e35`).

**Try:** flag 4 means a C++ `try` or an SEH `__try`, and nothing else. In cl 13's C2.DLL:
- **Function `+84h` bit 40000h** has only one writer, the function setup at `1076c215`, which copies the symbol's
  `+64h` bit 200h (C1's flag) into it. Toys at the game's flags show which source sets that bit: only `try`/`catch`. A
  try whose body can't throw (`try { g = 1; } catch (...) {}`) has the bit until the ordering, and it's cleared before
  the first loop pass (hook at `10768824`). Its try block is dropped, but its two unwind-map entries stay, with no action
  (maxState 3 for one destructor). A kept try gives an EBP frame and `mov [ebp-10h], esp`.
- **Symbol `+20h` bit 1000h** has no writer in C2, so it comes from C1. Only SEH sets it (`__except`, `__finally`,
  `__leave`, together with 8000h). Inline asm sets 8000h only, and `setjmp` sets 100h.
- **Block `+0A8h`** is a counter in the flow-graph builder (`1070c53d`), raised at IL ops 29Fh and 2AFh, the try region's
  ops. Blocks C2 makes later get -1. A function with only destructor states (CMatrix locals) has 0 in every block, so
  even with the function bit forced by hook, no loop gets flagged.
- Nothing else tested sets any of the three: `setjmp`/`longjmp`, `_alloca`, `__asm`, volatile or address-taken locals,
  a `__declspec(noreturn)` call, `__assume(0)`, `goto` loops, static locals, varargs, `throw`, or `#pragma optimize`
  ("a", "w", "y"; "g" off skips the optimiser).
- With flag 4 forced on every loop (scratch C2, the `+0A8h` test nopped) at the first or second loop pass, the loops
  aren't optimised at all. The `rep stosd` fill is gone, the node loop is test-at-top, and the bound is computed in the
  loop (12 of 49 blocks pair). At the third pass alone, nothing changes.

So in `CRoadBlocks::GenerateRoadBlocks` (4629e0), the original can't have used flag 4. Its FuncInfo has maxState 2 (the
two CMatrix unwinds), no try blocks and no extra unwind entries, an ESP frame and `___CxxFrameHandler`.

The late pass is a different matter. hd21's hooked C2 (`scratchpad/hd21/c2/hook.py`, `HD21_JAT`) worked on the
draft with a probe `if (volatile) goto END;` at the Width arm's end. Just before `10761e35`, it deletes the probe's
other instructions and makes its jcc a `jmp` to the increment. It moves that jump next to the arm's own `jmp`, and
sends the arm's jump to the store's label (L50369). The list then reads `[Width arm] mov ebp, ListNode; jmp INC; jmp
STORE; Lelse:`. The late pass pulls the chain (store, then script road block) up behind the second jump and copies the
increment over the first. The result is the original's 49 blocks in the original's order (0 out of order), 0x959 bytes,
and 6 bytes differ with relocations masked. Those 6 are one swap of ebx and ebp in the Width arm (`Reservation` and the
width sum). The draft without the probe gets that register right, so the probe's edge to END, alive through register
allocation, causes the swap. Two hook details matter. A jcc made into a `jmp` must also clear byte `[+0Bh]` and dword
`[+30h]`, or the late pass skips it: `10761ece` passes over any jump with a nonzero `[+30h]`. And deleting the
`mov ebp, ListNode` reload instead of moving it costs another 222 bytes.
