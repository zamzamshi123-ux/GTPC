# The scheduler works in regions of 82 nodes, and the float copies cl drops count as nodes

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** a long block (no branch for hundreds of instructions, calls included) has the original's instructions and
stack slots, but from some point on the integer instructions are woven into the x87 ones a few instructions earlier or
later than in the original, and it stays that way to the end of the block. `CClouds::RenderSkyPolys` (714650): 1947
bytes of it, with the same instructions between each pair of calls.

**Try:** read the `sched region` lines of the logging compiler. A block is scheduled in regions of 82 nodes counted from
its start (calls don't end one), and nothing moves across a region's edge, so the place of each edge decides what can be
woven together. The nodes aren't only instructions: C2's `#615` pseudo-instruction is one too (a `sched node` line with
no text), and it's what a float copy leaves when it's dropped. Returning a vector through its constructor leaves two (the
`Y` and `Z` arguments): `sink(gR + gF)` has two, the same sum written member by member into a local none, and
`operator*` taking its vector by value two fewer than by reference, with the same instructions each time. So the same
code can be scheduled differently from source that passes its floats through more or fewer copies. In `RenderSkyPolys`
the original's edge is 6 nodes later than ours in the first poly (its region starts at the `fxch` at 71495c, where ours
ends 5 instructions further on): six `* 1.0f` on that poly's last argument, which add one `#615` each and no
instruction, move the first difference from +30e to +48c. The natural form with six more copies there wasn't found, so
it's still a draft; `1.4f * Right`, `30.0f * (...)`, the sum's operands the other way round and `CVector(Right * 1.4f)`
give the same bytes as before. **Unconfirmed** that `#615` is only dropped float copies: it's what the small tests show.
