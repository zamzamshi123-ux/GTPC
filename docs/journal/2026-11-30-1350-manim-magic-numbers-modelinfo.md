# 2026-11-30: (manim) magic numbers: the model infos (#4583, part of #4452)

## Done

- `ModelInfo/ModelInfo.h`: the stores' sizes `NUM_ATOMIC_MODEL_INFOS` (14000), `NUM_DAMAGE_ATOMIC_MODEL_INFOS` (70),
  `NUM_LOD_ATOMIC_MODEL_INFOS` (1), `NUM_TIME_MODEL_INFOS` (169), `NUM_LOD_TIME_MODEL_INFOS` (1),
  `NUM_WEAPON_MODEL_INFOS` (51), `NUM_CLUMP_MODEL_INFOS` (92), `NUM_VEHICLE_MODEL_INFOS` (212), `NUM_PED_MODEL_INFOS`
  (278) and `NUM_2DEFFECTS` (100, also Get2dEffectStore's type), and Initialise's `CAR_PART_LOD_DISTANCE` (80, eight
  times).
- `ModelInfo/BaseModelInfo.h`: `MI_BASE_FLAGS_MASK` (0xff, the base bits that SetupVehicleUpgradeFlags keeps),
  `MI_DEFAULT_LOD_DISTANCE` (2000), and IncreaseAlpha's `MI_ALPHA_OPAQUE` (255) and `MI_ALPHA_FADE_IN_STEP` (16); the
  239 is `MI_ALPHA_OPAQUE - MI_ALPHA_FADE_IN_STEP`.
- `ModelInfo/AtomicModelInfo.h`: `MI_UPGRADE_ID_MASK` (0x7c00), and SetupVehicleUpgradeFlags' table sizes
  `NUM_UPGRADE_PREFIXES` (13) and `NUM_REPLACEMENT_PREFIXES` (8), each `+ 1` for the NULL that ends it.
  GetWetRoadReflection's 0x100 is the header's own `MI_WET_ROAD_REFLECTION`.
- `ModelInfo/ClumpModelInfo.h`: SetClump's `MI_SKINNED_BOUND_SPHERE_SCALE` (1.2). `WeaponModelInfo.h`:
  `WEAPON_FLASH_AMBIENT` (16). `ModelInfoAccel.h`: `MODEL_INFO_ACCEL_FILENAME_LENGTH` (20).
- `ModelInfo/PedModelInfo.h`: the hit col model's `PED_HIT_COL_BOUND_RADIUS` (1.5), `PED_HIT_COL_HALF_WIDTH` (0.5),
  `PED_HIT_COL_HALF_HEIGHT` (1.2) and `PED_ANIM_HIT_COL_HALF_SIZE` (1.2, the animated cube round the spine).
- `ModelInfo/PedModelInfo.cpp`: m_pPedIds' frame ids are HierarchyIds.h's `PED_TORSO`..`PED_KNEEL` (one entry per
  line now); the file includes HierarchyIds.h.

About 70 literals.

## Decided

- Android has all of these as literals and libGTASA's DWARF names none, so every new define is ours, marked
  `// real name unknown`. The ped frames' names are Android's (HierarchyIds.h, already in the repo).
- Left: m_pColNodeInfos' offsets and radii (a data table, as Android has it), FindOtherTimeModel's `strncpy(..., 4)` of
  `"_dy"`/`"_nt"`.
