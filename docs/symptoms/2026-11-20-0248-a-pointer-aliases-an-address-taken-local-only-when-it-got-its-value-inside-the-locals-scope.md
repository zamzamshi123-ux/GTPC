# A pointer aliases an address-taken local only when it got its value inside the local's scope

Family: order

**Symptom:** stores to an address-taken struct local (its members copied in before it's passed by reference) move
past a load through a pointer when the local is declared in a block, and stay ahead of it at function scope, or the
other way round. `CTheScripts::RenderAllSearchLights` (493e30): with `vecSearchLightSource` in the pLightSource arm's
block, as libGTASA's DWARF has it (script9.cpp:734), cl stores its z ahead of the `pLightSource->m_pMat` load
(`[edi+14h]`) and x and y after it; the original has all three stores ahead, as cl gives with the vector at function
scope (FAKEMATCH #2933, 15 bytes).

**Try:** look at where the pointer got its value, not where it's declared. In the logging compiler's `sched node` lines
a store to the local has the load as a successor (they may alias) only when the pointer's value was defined inside the
local's scope: assigned there or loaded from memory there. Measured on toys (crG; `CV v` stored member by member, then
`f(v, p->m)`), edges present (`yes`) or not:

| local `v` | pointer `p` | edges |
|---|---|---|
| function scope | local assigned anywhere | yes |
| block | local declared and assigned outside the block | no |
| block | local declared outside, assigned inside the block (before or after `v`'s declaration) | yes |
| block | assigned in an outer block, `v` in an inner one | no |
| block | assigned outside, copied into a block-local `q = p` | no (the copy is propagated) |
| block | `p->next` loaded inside the block | yes |
| block | `&p[i]` worked out inside the block from an outer `p` | no |
| either | a parameter never reassigned | no |
| block | a parameter reassigned in the block | yes |
| either | a global pointer, or `arr[i]` read in the block | yes |
| block | assigned at the top of the loop body, `v` in an `if` arm below it | no |

The other direction follows the same rule: a store through the pointer (`p->m = gf;` after `f(&v)`) is a predecessor
of the local's later loads only when `p` was assigned inside `v`'s block or `v` is at function scope, which is
45d060's case in 2026-11-16-2024. So cl treats a pointer whose value predates the local's scope as unable to point at
it (sound enough: the local didn't exist yet), and 2026-11-18-1531's "a pointer declared in its scope or an inner one"
is the declaration that usually goes with the assignment. In 493e30 pLightSource is assigned at the top of the loop
body (the DWARF has it at function level, line 708, with no assignment in the arm), so the DWARF's block scope can't
give the original's order: the arm would need a pointer defined inside it that neither libGTASA's rows nor its DWARF
show. When a local's stores or loads ignore a pointer in the original, and the DWARF puts the local in a block, check
whether the pointer's last definition before it is inside that block.
