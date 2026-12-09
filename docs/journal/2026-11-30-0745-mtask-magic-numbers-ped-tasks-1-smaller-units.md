# 2026-11-30: (mtask) magic numbers: the ped tasks, part 1 (#4501, part of #4452)

## Done

- The smaller task units, about 145 literals, each named in its own header:
  - `cover.h`: CCover::Update's scan frames, what gives cover and stops giving it, AddCoverPoint's same-point and
    same-direction tests (directions are 256ths of a turn), and FindAndReserveCoverPoint's search;
  - `TaskAllocator/formation.h`: the gather radii by group size, the cover FindCoverPoints takes, and
    `FORMATION_MAX_PEDS` for the two link arrays. formation.cpp's 30s and 24s are the existing `CPedList::MAX_NUM_PEDS`
    and `CPointList::MAX_NUM_POINTS`, and its follower loops' 7 is `CPedGroupMembership::LEADER`, as entryexits.cpp and
    PlayerPed.cpp write it;
  - `PlayerRelationships.h`: `MAX_PLAYER_RELATIONSHIPS` (libGTASA's DWARF name, an enumerator there) and the two record
    types;
  - `TaskTypes.h`: ComputeTaskCategory's three results;
  - `TaskManager.h`: ManageTasks' retry bound;
  - `TaskThreatResponse.h`, `TaskEmergencyServices.h`, `TaskFlee.h`, `TaskAnims.h`, `TaskSeekEntity.h`: timers,
    ranges, cruise speeds, health thresholds, the seeks' time and period, and the hand-signal count.
- Existing names used: `CAutoPilot::DRIVINGMODE_*` and `MISSION_*` for the drive tasks' driving styles and missions
  (`MISSION_HELI_CRASH_AND_BURN` for the swat rope's 58), `CEntityScanner::MAX_NUM_ENTITIES`, `CCoverPoint::COVUSE_LOWCOVER`,
  `ABA_FLAG_IGNORE_ROOT_TRANSLATION`, ModelIds.h's `MODEL_SHANDL`/`SHANDR`/`FHANDL`/`FHANDR` for the hand objects, and
  World.h's `NUM_SECTORS_X/Y - 1` for cover.cpp's sector clamps (as #4497 wrote streaming.cpp's).

## Decided

- Left as literals: anim blend deltas, g_ikChainMan's blend and priority arguments, `Say`'s arguments, sentinels such
  as `99999.9f`, and the written-out `Floor(x / 50.0f + 60.0f)` sector maths (as #4497 left streaming.cpp's).
- `CPedStats::m_nStatFlags & 0x80` (TaskThreatResponse.cpp) and `CObject::nNoTempObjects + 1 >= 150` (TaskAnims.cpp)
  stay: their names belong in PedType.h and Object.h, with those flags' and limit's other users.
- CTaskComplexFollowPedFootsteps' `GetSize() < 8` stays: it's CPointRoute's `MAX_NUM_ROUTE_ELEMENTS`, which is
  private (C2248).
- `taskallocator.cpp` isn't in this part (taskallocator.h is in #4456).
