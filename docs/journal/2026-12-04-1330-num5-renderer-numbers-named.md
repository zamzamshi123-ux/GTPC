# 2026-12-04: (num5) Renderer.cpp's numbers named (#4452)

Renderer.cpp's literals left after num1's tuning comment: the frustum scans' points, the scan lists and the models'
alpha.

## Done

- Renderer.cpp, invented: `NUM_FRUSTUM_POINTS` (the 13 points ScanWorld, RequestObjectsInFrustum and
  GetObjectsInFrustum transform), `SECTOR_SCAN_DIST` (300: the near sector scan's reach, and the far clip the request
  and list scans set) and `NUM_SCAN_LISTS` (ConstructPtrList's five lists, the scan functions' loop count).
- Existing name: BaseModelInfo.h's `MI_ALPHA_OPAQUE` for the model infos' alpha tests and resets.

## Decided

- A comment gives the frustum points' layout (the camera, the far plane's corners, the same at SECTOR_SCAN_DIST and at
  a fifth of the size, which nothing reads) and frustumTri's point counts, in place of a name per subscript.
- Comments for the sector centre (WORLD_TO_SECTOR backwards plus half a sector) and the two alpha test references.
- `#define`s and existing names only, no new includes. Same bytes.

`tools/bare-literals.py`: Renderer.cpp 138 → 113 (the 58 frustum subscripts the comment explains still count).
