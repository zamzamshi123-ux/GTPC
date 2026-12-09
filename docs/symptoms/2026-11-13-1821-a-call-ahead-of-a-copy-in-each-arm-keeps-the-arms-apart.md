# Out-of-line calls merged across switch arms where the original keeps them apart: the call comes first in each arm

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: order

**Symptom:** a switch (or if chain) whose arms each set a vector and a float, for example `vecFinalPoint = vec1;
fFinalDistance = (centre - vec1).Magnitude();`, where the original's frame is smaller and its function longer: each
arm's `operator-`/`Magnitude` calls stay in the arm, with their own temporaries' slots, while cl 13 tail-merges the
calls of several arms. The original's arm shows the call first and the vector's member copies after it, and Android
writes the vector first.

**Try:** write the statements in the order the original's code shows, the call's assignment first and the copy last
(`fFinalDistance = (centre - vec1).Magnitude(); vecFinalPoint = vec1;`). The copies then end each arm, they differ
from arm to arm, and nothing merges. `CCollision::ProcessSphereTriangle` (416ba0) went from 177 sequence-diff
instructions to 2 with that in all eight arms (case 3's `fabs` copy ahead of its vector too); the last two were a
scheduling place that needed one `#615` node fewer ahead of it, which was a header bracket kept for another draft
(Vector.h's `float oof = (1.0f / f);`), and it matched without it. Brackets round the calls (a FAKEMATCH) had only
taken it from 211 to 132.
