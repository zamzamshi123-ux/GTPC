# 2026-11-30: (mgc) magic numbers: the pools (#4458, part of #4452)

## Done

- `Core/Pools.h`: CPools::Initialise's 17 pool sizes as `NUM_*` defines, and the slots sized by hand
  (`TASK_POOL_SLOT_SIZE`, `EVENT_POOL_SLOT_SIZE`, `PEDATTRACTOR_POOL_SLOT_SIZE`, the 64-bit port's
  `VEHICLE_POOL_SLOT_SIZE_64`), each defined once under the conditions #4430 chose, so the typedefs and Pools.cpp's
  `static_assert`s read the same names.
- `Templates/Pool.h`: the flag byte's layout (`POOL_FLAG_IS_FREE`, `POOL_FLAG_IS_FREE_SHIFT`,
  `POOL_FLAG_REFERENCE_MASK`) and a handle's (`POOL_INDEX_SHIFT`, `POOL_INDEX_FLAGS_MASK`).
- The pool sizes' users elsewhere: CReplay's conversion tables and their loops, CWorld's `MIs` (one per vehicle slot),
  CPed::IsPointerValid's bound and shift, and replay's packet vehicle index.
- The other pools' literal sizes: `NUM_ENTRY_EXITS` (entryexits.h), `NUM_QUADTREE_NODES` (QuadTree.h),
  `NUM_VEHICLE_STRUCTURES` (VehicleModelInfo.h), and the car env-map pipeline's three (CustomCarEnvMapPipeline.h).

## Learned

- Neither Android's text nor libGTASA's DWARF names any of these: Android has the same literals (larger PtrNode,
  building, dummy and entry-exit pools). Every name is ours, marked `// real name unknown`, in Android's `NUM_` style.
- replay.h now includes Pools.h for its two arrays. The four count-fragile units that read replay.h (Camera,
  Init_overlay, streaming, train) already read Pools.h, and `count-windows.py --shifts -2:2 --check` keeps every
  window at least config/count-windows.csv's.

## Decided

- `#define`s only, as #4452 says: no symbol in cl 13's numbering and no data. Same bytes, counts and .bss.
