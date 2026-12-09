# 2026-11-30: (mped) magic numbers: the population (#4512, part of #4452)

## Done

- `Peds/PedType.h`: `NUM_GANGS` (10), for CGangs' tables, CPopulation::ms_nNumGang and every loop over the gangs in
  Population.cpp, PopCycle.cpp and streaming.cpp (the loops mgc's streaming entry left for the population).
- `Peds/population.h`:
  - the group tables: `NUM_PED_GROUPS` (57), `NUM_POP_PED_GROUPS` (33, m_TranslationArray's rows, with
    `POP_WORLD_ZONES`), `MAX_PEDS_IN_PED_GROUP` (21), `NUM_CAR_GROUPS` (34), `MAX_CARS_IN_CAR_GROUP` (23) and the empty
    slot's `POP_GROUP_EMPTY_SLOT` (2000);
  - CLoadedCarGroup's `MAX_LOADED_CAR_GROUP_MEMBERS` (23) and `NUM_LOADED_GANG_CAR_GROUPS` (11);
  - the interior heights, the default ped caps, the creation ring's radii and the gangs' extra distance, ManagePed's
    removal distances and on-screen keep times, the dead peds' fade times, ManageAllPopulation's batches and the free
    ped slots RemovePedsIfThePoolGetsFull keeps.
- `Peds/PopCycle.h`: `POPCYCLE_TIMESLOTS` (12), `POPCYCLE_MAX_DEALER_STRENGTH` (15) and ShouldDealerBeStreamedIn's
  `POPCYCLE_MIN_DEALERS_TO_STREAM`.
- `Peds/Ped.h`: `NUM_WEAPON_SLOTS` (13), for m_WeaponSlots and Ped.cpp's two loops over it (asked for by mscr and mwep).
- Existing names now used in Population.cpp: the world zones (`POP_WORLD_ZONE_*`), the decision makers
  (`CDecisionMakerTypes::DECISION_MAKER_PED_INDOORS`, `_PED_COP`, `DEFAULT_DECISION_MAKER`), the gang car ratings
  (`CARRATING_GANG1`/`10`), the specific drivers' and the default ped's model ids (Core/ModelIds.h), the streaming
  flags, the riot telly's and the dead ped's anims, the katana and the sex toys' weapon range, and the wander tasks'
  move states, the gang placement's `DEFAULT_TASK_ALLOCATOR_RANDOM`, and IsCorrectTimeOfDayForEffect's queue types
  (`QT_ATM`, `QT_SEAT`, `QT_BUS_STOP`, `QT_PARK`, 2DEffect.h's ePedQueueType).

About 170 literals.

## Decided

- The vehicle lists (5, 7, 8 and the `case 0/1/2/8` switch) stay as literals: carctrl.h, which has CARRATING_*, lacks
  2, 7 and 8, and Control isn't this subsystem's.
- The written-out sector maths (`/ 50.0f + 60.0f`) stays, as in mgc's streaming entry; only TestSafeForRealObject's
  clamp to 120 is named.
- PopCycle.cpp's `== 7` (the default ped) stays: that unit doesn't read Core/ModelIds.h, and I didn't add an include
  for one site.
- The one-off tuning (sunbathers' hours, the Grove Street box, beach objects' removal distances, attractor scan sizes)
  is left.

## Next

- PedIntelligence, PedGroup, PedAttractor; then Ped, PlayerPed, CopPed, PedFight, PedIK (#4512).
