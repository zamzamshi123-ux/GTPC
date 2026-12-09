# asm9: CSkidmarks::Render matches; notes on five other drafts

**Done:** `CSkidmarks::Render` (720640, #310) matches. It has a second vertex pointer and a dead flag block with two
counter-indexed constant stores, both tagged FAKEMATCH #2732. The dead stores keep cl's unroller from copying the loop,
which every early-address form of the second vertex had triggered. They also turn the first position sum's tied
pointer temporaries round (symptom 2026-11-16-0001).

**Measured, not applied** (notes in each draft):
- 60dc50 FindWeaponLockOnTarget: a dead read `vecDiff.y + vecDiff.z` fixes the tag's square sum (20 -> 16 masked). The
  zero pushes and the latch pieces are still open.
- 575130 PrintMap: KeepIt nests ahead of the loop (1-26) and on DrawRadarSectionMap's `i` (1-32), with d = 0 and 2.
  Each is 8 or 13 masked.
- 4caae0 rwD3D9RasterCopyQuad: dead blocks, a block-local raster copy and a cube local all leave the same bytes.
- 45d060: an empty `__asm { }` changes nothing, and `__asm nop` rewrites the function.

**Next:** the unroll lever may fit other drafts whose natural pointer forms unroll.
