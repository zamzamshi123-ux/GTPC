# VC6 hoists every invariant expression whose block dominates the loop's exits, a `?:` included

Folded into docs/decompiling.md#loops on 2026-11-15.

Family: loops

**Symptom:** a RenderWare draft computes an invariant expression (for example a `?:` with constant arms, which VC6
turns into `neg; sbb; and; add`) once before a loop, while the original computes it on every pass. Look for the
draft's result held in a register or slot of its own and copied into the variable at the loop's top.

**Try:** VC6's loop-invariant code motion (C2 9044 `vc6licm_TryHoistTuple`, 10750af0, run on every block of every
loop by 1074e90b) has no cost, register-pressure, nesting-depth or select test. Under VC6 it hoisted all eight
selects of one call, four of them into stack slots, and it hoisted a `p + 1` and a select out of three nested loops.
The size limit of 100 blocks (`-Loop#`) only turns off the induction-variable passes that run after it.

An expression stays in the loop only if one of these holds:

- one of its variables can change in the loop. That means a local or parameter assigned in the loop, or a `volatile`
  one. It also means an address-taken variable, a global or a member read through a pointer when the loop has a call
  or a store through a pointer.
- its block doesn't dominate every exit of the loop: a `return` or `break` before it, a `continue` arm that skips
  it, or a `while (1)` whose exit test is a `break` at the top. VC6 doesn't rotate that last loop, but cl 13 does and
  then hoists.
- it is written as an `if`/`else`. VC6 if-converts that into the same `neg; sbb; and; add` only after the hoisting
  pass.

A plain parameter that isn't address-taken stays invariant across calls and pointer stores. cl 13 (game code) gives
the same verdict on 23 of the 24 tiny cases (t2.c, t4.c and t5.c in the vc6licm kit). The odd one out is
`while (1) { if (c) break; ... }`, which cl 13 rotates and then hoists from. 759790 TriStripStripTris: either way of keeping its select in the
loop (`if`/`else`, or a `volatile` probe) brings back the original's per-pass `ebp` select. But the constant 0 then
loses its register, so masked goes from 69 to 91–96. The original differs in a second place as well.
