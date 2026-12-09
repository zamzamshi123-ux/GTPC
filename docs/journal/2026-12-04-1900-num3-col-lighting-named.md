# 2026-12-04: (num3) the col shapes' full lighting named (#4452)

117 calls of CColSphere::Set and CColBox::Set across src/Game passed their lighting as a bare 255: the ped and car
part spheres Init_overlay.cpp builds, the climb task's probe spheres (TaskJumpFall.cpp), the wheel spheres, and the
test spheres of the camera, world, events, tasks and weapons.

## Done

- Each is now `COL_LIGHTING_FULL` (0xff), the name BuildCacheOfCameraCollision already used for the same argument.
  Lines past 120 columns are wrapped.
- `COL_LIGHTING_FULL` moves from ColTriangle.h to ColData.h (ColData::m_lighting's header), which ColSphere.h,
  ColBox.h and ColPoint.h include, so every caller of the two Sets sees it without a new include. ColTriangle.h keeps
  the byte's layout and `COL_LIGHTING_DEFAULT`, with a pointer to it.

`tools/bare-literals.py src/Game`: 19,387 → 19,270 counted.

## Decided

- The surface and piece arguments stay as they are (0, or the enums already there).
- A macro moved between headers adds no symbol, so no count window moves. Same bytes.
