# Loop pointer steps tie and issue in block order

Folded into docs/decompiling.md#the-scheduler on 2026-11-15.

Family: loops

**Symptom:** at the end of a loop body that walks several arrays, the `add reg, stride` steps of cl's loop pointers come
in another order than the original's, with a store's displacement adjusted to match (`fstp [eax+24h]; add eax, 48h`
against the original's `add eax, 48h; fstp [eax-24h]`), and nothing else differs. `CSkidmarks::Render` (720640) has
`add esi, 4; add edx, 0Ch; fstp; add eax, 48h` where the original has `add esi, 4; add eax, 48h; fstp; add edx, 0Ch`.

**Try:** read the scheduler's `sched node` lines for the steps first. In 720640 all three have `prio=5120` (height 4, one
successor, the latch's `cmp`), and two of them are ready in the same cycle, so the tie goes to the one first in the
block: their order there, which none of 47 statement orders in the body moved (any order of the second vertex's four
statements, of the first's, the vertex pointer declared earlier). So it's the order cl made the loop pointers in, not a
statement's place; look for what else could make them in another order (another reference shape for one array) before
reordering statements.
