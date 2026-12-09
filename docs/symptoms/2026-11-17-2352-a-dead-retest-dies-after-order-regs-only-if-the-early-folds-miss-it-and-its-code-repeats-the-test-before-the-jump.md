# A dead re-test dies after `order regs` only if the early folds miss it and its code repeats the test before the jump

Family: flow

**Symptom:** you want an edge that cl 13 still has when its block order is fixed (the reverse postorder and the three runs
of the loop pass, docs/symptoms/2026-11-17-2125-*) and has lost in the final code. So you write a dead re-test of a value
the code just tested (`if (p) {...} else { if (p) goto IN; ... }`), and it is either gone before the loop passes or still
there at the end.

**Try:** check which pass removes it. After `order regs` two rules of the jump optimiser remove such a jump: `thread`
(`10752758`) sends a jump past code at its target that is the same as the code right before the jump, and `flags`
(`1075679e`) sends a jcc whose target's first real instruction is a jcc to the place that jcc's condition implies. It
reads only the condition codes, through two tables of `cond x cond` bits (`10852640` for "implies not taken", which goes
to the label after the second jcc, and `108525c0` for "implies taken", which follows its target up to four times). It
never checks which instruction set the flags. So the re-test has to start at the jump's target with the same instruction
as the test before the jump. The jcc then reaches a bare jcc and `flags` decides it, which leaves the re-test block dead.
Before that, `retarget known` in `107355ee` (the folding pass between the first and second loop-pass runs) and the passes
up to `1071c3bd` fold every such re-test of a register or of a plain memory value. In toy units that covers `if (a < b)`
twice, a pointer, a `bool` merged from `&&`, and a `short` member, with or without a store between. A re-test after a
store that may alias it is reloaded and stays for good. Only a value those passes don't track survives to `order regs`.
A `volatile` read does. So does a bitfield test, as in `CCarAI::UpdateCarAI`'s `GetIsLawEnforcer()` re-tests, which
`thread` plus `flags` remove late. A volatile read that compiles to a different instruction than the first test
(`cmp byte ptr [ecx], 0` after `mov dl, ...; test dl, dl`) is never threaded, so it stays. When the jcc's other side was a
`jmp` to the store, the new label `flags` made in front of that `jmp` had its jump moved straight to the store right
after (logged as `same`). So the jump-only block that was left died too.

In `CRoadBlocks::GenerateRoadBlocks` (4629e0): `if (((volatile CWanted *)pW)->m_nChanceOnRoadBlock) goto LATCH;` at the
else arm's head, with `pW` the outer test's `FindPlayerWanted(-1)`, compiles to `cmp word ptr [eax+28], si`, the outer
test's own instruction. It lay right after the Width arm through all three loop passes and `order regs` (with hd9's
`Probe` jumps for the reverse postorder), then `thread` and `flags` sent the outer `je` straight to the store, and the
whole block went. The `je` went to the store itself and not to a `jmp` before it, so no jump was left for the late pass
to pull.
