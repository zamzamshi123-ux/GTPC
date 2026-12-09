# 2026-11-30: (mtask) magic numbers: the ped tasks, part 2: TaskJumpFall (#4501, part of #4452)

## Done

- `TaskJumpFall.h`: 96 defines in commented groups before the classes that use them (get up, fall, fall and stay
  down, in air and land, in air, land, fall to death, jump, climb, jet pack, stuck in air); 176 sites in
  TaskJumpFall.cpp.
- Existing names: ModelIds.h's `MODEL_JETPACK` for DropJetPack's pickup, and `PED_COL_SPHERE_HEAD` for
  HasPedHitHead's sphere index.
- Every new name is invented and marked `// real name unknown`: Android has the literals, and libGTASA's DWARF has no
  enumerators for them.

## Decided

- `#define`s only, each the literal it replaces with the same suffix; negative values keep their minus at the use
  site or are parenthesised. The enumerators go into plain compares, case labels, array bounds and non-overloaded
  int parameters.
- Left: blend deltas; values already held by statics and TweakFloats; the fall directions 0..3 (CPed's local
  directions, for Ped.h); the gravity step `0.008f` and the `* 50.0f` per-second speeds (physics/timer); the bloody
  footprints in Launch (CPed's footprint values, for Ped.h); the jet pack's stick scales (Pad's); CreateColModel's
  sphere and box data and ScanToGrabSectorList's sphere indices, which a comment already explains.
