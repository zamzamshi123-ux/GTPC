# WaterLevel.cpp's drafts (#287)

**Done:** five of the fourteen drafts match: `SetUpWaterFog` (FAKEMATCH #1678, the fog top in a local),
`ScanThroughBlocks` (FAKEMATCH #1679, doubled parentheses round the frustum point conversion), both
`SplitWaterRectangleAlong*Line` (a `(float)` on the divisor) and `RenderWaterRectangle` (FAKEMATCH #1685, the y split
written out as cl would inline it). `CalculateWavesForCoordinate` went from 74 bytes to 4 (the highlight's products in
parentheses), `AddWaterLevelTriangle` from 106 to 67 (signed bitfields in `CWaterTriangle`/`CWaterQuad`).

**Learned:** see the three symptom files of this time. The logging compiler shows `SplitWaterRectangleAlongYLine` turned
down before scoring (`cost78=706`, early=-1, as everything over ~470 here), so the in-place bodies can't come from the
call.

**Left, and what I'd try next:**
- `CalculateWavesForCoordinate` (4 bytes): the highlight's x product loads 0.577 first in the original; nothing in the
  expression reaches it, so look ahead of it (the first-use rule in 2026-11-11-0000-commutative-load-order-*).
- `AddWaterLevelTriangle` (67): the last branch's moves and a tail merge with the first branch.
- `AddWaterLevelQuad`: the original's frame holds a whole `Vtces[4]` and OfMin/OfMax in memory for the loop's first
  iteration.
- `RenderHighDetailWaterRectangle`, its `_OneLayer`, `RenderWakeSegment`, both triangle splitters and `RenderBoatWakes`:
  register and stack-slot allocation; nothing tried here moved them.
