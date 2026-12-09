# 2026-11-30: (mped) magic numbers: peds, the player and cops (#4512, part of #4452)

## Done

- `Peds/Ped.h`: `PED_NO_HIT_HEAD_HEIGHT` (99999.99), m_fHitHeadHeight's "nothing above", at Ped.cpp's four sites.
- `Peds/copped.h`: `NUM_COP_CRIMINALS` (5), for m_aCriminalsImAfter and CopPed.cpp's four loops over it.
- `Peds/PlayerPed.h`: `PLAYER_GROUP_DISBAND_HOLD_TIME` (1200), the group control's hold time, at its four tests.
- Existing names now used:
  - Ped.cpp: `MODEL_MOLOTOV` (344), `MODEL_NULL` (model 0, peds.ide's `null`: CJ) and the fire truck's `CAR_MISC_B`
    (HierarchyIds.h); the comments that spelt the values out go.
  - PlayerPed.cpp: abTempNeverLeavesGroup's size is `CPedGroupMembership::MAX_NUM_MEMBERS`, and TellGroupToStartFollowingPlayer's
    allocator is `DEFAULT_TASK_ALLOCATOR_RANDOM`.

About 25 literals.

## Decided

- Ped.cpp's ammo caps (99999), the gang members' ammo, the cop types' accuracies and shoot rates, the ped's bone
  table and the one-off physics, audio and fx floats stay as they are. The ammo cap wants Weapon.h's name from #4506.
- PedFight's `mFlags & 8` is a handling flag: Vehicles' to name (#4498).
- PedIK.cpp's angle limits stay: they're the IK's tuning table, each used once.
