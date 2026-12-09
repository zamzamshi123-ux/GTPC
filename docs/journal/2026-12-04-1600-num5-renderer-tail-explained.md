# 2026-12-04: (num5) sprite2d.cpp's, StencilShadows.cpp's, occlusion.cpp's and CustomCarPlateMgr.cpp's numbers explained (#4452)

These four had no #4452 note yet. Their numbers are geometry and data, with no names to borrow: Android writes the
same literals.

## Done

- sprite2d.cpp: the immediate-mode quads (4 vertices, 6 indices, corner subscripts), the 1/1024 texture offsets,
  full alpha and the helpers' local sizes.
- StencilShadows.cpp: the shadow volumes' triangles and quads.
- occlusion.cpp: a box occluder's 8 corners, 6 faces and the edges between them; degrees.
- CustomCarPlateMgr.cpp: the plate text's layout, the charset grid's columns and rows, and platecharset.dat's palette
  lines.

## Decided

- Comments only. Same bytes.
