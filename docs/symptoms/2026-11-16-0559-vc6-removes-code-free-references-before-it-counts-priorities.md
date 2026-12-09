# VC6: a reference with no code of its own never reaches the priority count

Family: locals

**Symptom:** under VC6 (RenderWare), a probe (a store of a variable to a global) shows that a variable needs more
priority to be coloured ahead of a neighbour, and you look for a source form that adds that reference without adding
an instruction. In 761170 the atomic arm's lighting flag needs +22 prio to beat curLight, and a store of it in the
inner light loop gives +44. None of these code-free forms moved any prio or changed the object: `(void)x;`,
`if (x) {}`, `x = x;`, `x |= 0;`, an assignment through a local holding the constant, and a local copy (of a
pointer read in the block, of a count, or of `&list`) used once in the same block. VC6 folds them before the
`block`/`uses` lines of the colour log are written. `x = x ? TRUE : FALSE;` is counted, but it has code.

**Try:** don't spend runs on code-free probes. To raise a variable's prio with no code, the block it's referenced in
must count more ranges that survive folding (by the prio formula of 2026-11-14-2301, the block's weight is its loop factor times its range count, so each
extra range in a block where the variable is used and its rival is only live through closes the gap by three times
the loop factor; not measured here), or the rival must be referenced in fewer heavy blocks. Separately, `mov eax, ebx` at the end of one
arm and `mov eax, edi` at the end of the other, both feeding one test after the join, point to two variables (one per
arm, copied into a third at each arm's end). The pieces of one split variable join through its stack slot, not with a
register copy. In 761170 that form, with the probes, gives the SDK object's copies and both arms' first loops
(197 -> 118 raw, including the probes' own stores).
