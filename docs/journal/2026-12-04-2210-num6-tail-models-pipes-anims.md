# 2026-12-04: (num6) VehicleModelInfo.cpp's, CustomCarEnvMapPipeline.cpp's, TaskAnims.h's and protCheck.cpp's numbers (#4452)

More of the long tail: files with no #4452 note.

## Done

- CustomCarEnvMapPipeline.cpp: VehicleModelInfo.h's `VEHICLE_MATCOL_*` and `VEHICLE_MATCOL_MASK` for the eight marker
  colours its switch takes as black (the same values: a colour read as a little-endian word), in the same order.
- TaskAnims.h: AnimManager.h's `ANIM_NAME_LENGTH` and `ANIM_BLOCK_NAME_LENGTH` for the three name buffers (the second
  is the animation's block, as GetAnimationBlock reads it); a line for the 4.0f blend deltas.
- A comment for what stays bare in VehicleModelInfo.cpp (name prefixes, the four colours and lights by index, seat
  counts), CustomCarEnvMapPipeline.cpp (light colours, scales) and protCheck.cpp (the SecuROM debug display).

## Decided

- Existing names only, no new includes. Same bytes.

`tools/bare-literals.py --per-file`: CustomCarEnvMapPipeline.cpp 36 → 28, TaskAnims.h 31 → 25; VehicleModelInfo.cpp
28 and protCheck.cpp 34 are covered by block comments, which the scan doesn't see.
