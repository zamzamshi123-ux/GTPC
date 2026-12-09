# VC6's /G5 scheduler pairs like a Pentium and folds pointer steps

Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-15.

Family: order

**Symptom:** in a RenderWare draft (VC6, `/G5`) an integer instruction sits one place off among x87 ones, a memory
read comes out ahead of the `add`/`lea` that sets its base (with another displacement), or a region's branch issues
later than its dependences say, and cl 13's scheduler rule (2026-11-14-2251) doesn't predict it.

**Try:** VC6 targets the Pentium (model 2), not cl 13's `/G6` model 3. Its region cut, priority structure, ready list
(priority, then block order) and restart-from-the-top walk are cl 13's, but the rest differs. Read from VC6's
`C2.DLL` (`1070ecdd` model, `10715a7c` pick, `1075f249`/`1075f2ee` units and pairing, `10715ce0`/`10715d3e` vetoes,
`107152d3`/`1076f797`/`1076faa8` folding, `1070f855`/`1070f9e7` latencies) and replayed by a simulator on all 96 RW
files' logs: 11776 of 11795 regions come out exactly as logged (cl 13's rule on the same logs: 9350).

- **Priority** = `height*8192 + succs/32`, + 65536 for a memory read, + 65536 for a float instruction that writes
  memory. No branch-compare bonus, no +1.
- **Two per cycle, Pentium pairing.** The first node of a cycle takes the U pipe and needs its unit's U and V free; the
  second issues only if it pairs with the first: two simple integer instructions (`mov`, `lea`, `add`, `sub`, `and`,
  `or`, `xor`, `cmp`, `inc`, `dec`, `push`, `pop`; `adc`/`sbb` only first, a `jcc` only second), or an x87 arithmetic
  instruction or `fld` followed by `fxch`. An integer and an x87 instruction never issue in one cycle, and C2's
  pseudo-ops (the `#611 paren` of a bracket) and the unpairable instructions (shifts, `test`, `neg`, `not`, `movzx`,
  `call`, `jmp`, `cdq`, `fst`/`fstp`, `fild`, `fist`, `fldz`...) issue alone, a cycle each. 25336 two-node cycles in the
  logs: no exception. `imul` needs every unit free, and an `fmul` never issues in the cycle after an `fmul`.
- **Pointer-step folding.** A memory read may issue before the `add r, imm`/`add r, r`/`lea r, [..]`/`inc`/`dec` that
  sets its base (its displacement absorbs the step) when the edge is a pure true dependence (the read doesn't overwrite
  a register the step reads) and neither is a call or branch; and a step may issue before an earlier reader of its
  register, unless that reader is ready within a cycle. A node a fold leaves with no successor then waits for the
  region's branch, which can hold the `jcc` back. cl 13 does this too but without the veto.
- **Latencies** (all printed in the log): an address-generation interlock (+1 when the next instruction uses the
  register as a base or index), +1 from `fadd`/`fmul`/`fld` to the `fst(p)` of its result, 0 between two pushes or two
  pops, 1 for an output dependence (cl 13: 0), 0 after a paren node; no partial-register stall.

So to place an instruction among x87 ones in a RW draft, count cycles with these rules: every bracket pair round float
arithmetic is a cycle of its own, and an integer instruction can't share a cycle with an x87 one, so it goes into the
first cycle where it is the highest-priority node that is ready, or the second after a simple integer one. Kit: `/home/owner/.cache/gtasa-pc/ida/vc6cs/kit/` (`sim6.py` replays a
log's regions and takes ablations, `probe6.py` tries paren-node insertions against the original's order).
