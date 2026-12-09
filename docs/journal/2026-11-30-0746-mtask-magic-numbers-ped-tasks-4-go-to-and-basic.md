# 2026-11-30: (mtask) magic numbers: the ped tasks, part 4: TaskGoTo and TaskBasic (#4501, part of #4452)

## Done

- `TaskGoTo.h`: 70 defines (the go-to look-ats, route corners, wander, chat partners, avoid other peds, go to
  point shooting/aiming); 120 sites.
- `TaskBasic.h`: 58 defines (the local directions `PED_LOCAL_DIR_*` for the hit-response and die switches, the phone,
  the sunbathe, the sit idle, the blood pool) and `IK_MANAGER_NUM_SLOTS` next to the existing `IK_SLOT_*`, also
  sizing `m_pIKChainTasks`; 99 sites.
- Existing names: `CEntityScanner::MAX_NUM_ENTITIES` for the five scan loops, `MAX_SEQUENCE_SIZE` in
  CTaskComplexSequence::AddTask.
- Every new name is invented and marked `// real name unknown`: Android has the literals, and libGTASA's DWARF has no
  enumerators for them.

## Decided

- `#define`s only, each the literal it replaces with the same suffix; negative values keep their minus at the use
  site or are parenthesised. The enumerators go into plain compares, case labels, array bounds and non-overloaded
  int parameters.
- `PHONE_OUT_MODEL_ANIM_TIME` is the double `1.566`, as the original compares it.
- Left: blend deltas and the IK calls' arguments; the `* 50.0f` per-second speeds and ms/second conversions; the
  percentage bases; the blood pool's colour; the phone's `RemoveWeaponModel(330)` (`MODEL_CELLPHONE`, but no
  TaskBasic header reads ModelIds.h).
- TaskPlayer isn't in this part.
