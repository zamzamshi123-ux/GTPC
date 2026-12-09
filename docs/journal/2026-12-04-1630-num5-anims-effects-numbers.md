# 2026-12-04: (num5) AnimManagerData.cpp's and fxInfo.cpp's numbers (#4452)

## Done

- AnimManagerData.cpp: AnimManagerData.h's BONETAG_* enum (the DWARF's) for ConvertBoneTag2BoneName's 32 cases and
  ConvertPedNode2BoneTag's 18 results; `ANIM_STD_NUM` for aStdAnimations' extern size. ConvertPedNode2BoneTag's cases
  are HierarchyIds.h's PED_* frames, left as numbers with a comment (the file doesn't include HierarchyIds.h), as is
  AnimManagerData_overlay.cpp's 191 (it doesn't include AnimManagerData.h).
- fxInfo.cpp: a comment for the attribute counts, values[] subscripts, the effects.fxp version and the defaults.

## Decided

- Existing names only, no new includes. Same bytes.

`tools/bare-literals.py`: AnimManagerData.cpp 64 → 16, fxInfo.cpp 66 (comment only).
