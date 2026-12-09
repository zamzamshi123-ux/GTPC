# A pointer set again for each group gives the groups memory edges between them

Family: order

**Symptom:** a run of stores through one pointer at constant offsets (vertices, `p[0].x`, `p[1].x`...) where cl's
scheduler interleaves the groups: it hoists a later group's loads, `xor` or colour packing above an earlier group's
stores, or sinks one kind of store (the colours) below all the others. The original keeps each group's stores in
statement order. idasched's replay shows it isn't a tie: the original's DAG has edges ours lacks. The cause is that
accesses through ONE definition of a pointer at different constant offsets get no memory edge to each other.

**Try:** set the pointer again before each group (`pv = &base[1];`), so that each group's accesses go through another
definition. C2 can't tell those apart, so every store gets an edge to each later group's accesses. Then each group's
stores issue in statement order. `CSprite::Set4Vertices2D` 70e1c0 (54 bytes off) and 70e2d0 (148) matched this way, and
so did `sub_710d50` 710d50 (326) with `pBase = sub_70F930(n); pVertices = &pBase[k];`. In 70e1c0's log the first
vertex's `fst [eax+12]` went from 25 successors to 41. A stepping `pv++` instead adds an `add eax, 1Ch` (196 bytes off).
One pointer indexed (`&pv[n]`) doesn't help either. Android steps with `pv++`, so the reassignment is tagged FAKEMATCH
#2826.
