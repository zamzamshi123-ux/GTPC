# 2026-11-30: (mlfa) magic numbers, the ped tasks (9): hold, pick up, put down, duck and the task allocators (#4501, part of #4452)

## Done

The leftovers of #4501: the rest of TaskSecondary.cpp (#4521 did its facial part) and taskallocator.cpp, which
#4456's closure freed.

- TaskSecondary.h: 26 new `#define`s, all invented and marked `// real name unknown` (Android writes the literals):
  - the hold task's orientate flags, `HOLD_ENTITY_ORIENTATE_PED` (1) and `HOLD_ENTITY_ORIENTATE_BONE` (0x10), the only
    bit SetPedPosition tests;
  - DropEntity's throw speeds and the thrown entity's quiet sound (`HOLD_ENTITY_THROW_*`);
  - ChoosePutDownHeight's line test and its two drop heights (`PUTDOWN_TEST_*`, `PUTDOWN_HIGH/MIDDLE_MAX_DROP`);
  - CTaskComplexGoPickUpEntity's long-side ratio, upright test, go-to radius, heading, middle height and the stick push
    that aborts the player's walk (`PICKUP_*`);
  - CTaskSimpleDuck's countdowns, the shots-whizzing restart time and ControlDuckMove's step and sidestep thresholds
    (`DUCK_*`).
- Existing enums: `PED_HANDR` for the pick-up's bone 6 (as Android's own put-down constructor writes it),
  `MISSION_BRAIN_OBJECT` for `ObjectCreatedBy == 6` (Object.h).
- taskallocator.h: 6 new `#define`s (`TASK_ALLOCATOR_*`: the cover search radius, the look-about time range, the
  kill-threats update time, the drive-by's abort range and frequency). taskallocator.cpp: `CPedGroupMembership::
  MAX_NUM_MEMBERS` for the group-sized arrays and loops (the 8s), and `CPedGroupMembership::LEADER` for the followers'
  `i < 7`.

About 70 literal sites in 4 files. No new `#include`: TaskSecondary.cpp reads Object.h and HierarchyIds.h already,
taskallocator.cpp reads PedGroup.h before its uses.

## Decided

- Anim blend deltas, the competence argument of CTaskComplexKillPedOnFoot, unit values (±1.0f move commands), the
  -999.0f sentinels, `PI / 4.0f` and the 1000.0f ms conversions stay literals, as in #4521.
- taskallocator's `CTaskSimpleStandStill(999999, ...)` stays: the name for it (`SCRIPT_STAND_STILL_FOREVER`) is in
  script.h, which the unit doesn't read.
- Long lines are re-wrapped at 120 columns.

## Gates

build.py `matches` (23343eaae1b8ec10; normal as config), try-func --all 0 failed, `--nonmatching` built (0 C4005),
check-relocation: 0 bytes unexplained, 0 alignment lost.
