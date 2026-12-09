# 2026-12-04: (num3) streaming's numbers named (#4452)

streaming.cpp was on num1's list of files that aren't simple tuning: its ids are model numbers, population groups,
levels and array sizes.

## Done

- `Streaming.h`: Android's `NUM_STREAMED_SCRIPTS` (`RESOURCE_ID_LISTS - RESOURCE_ID_SCM`, ReInit's 82 scripts), and
  `NUM_STREAMING_FILES` (ms_files) and `MAX_PEDS_LOADED` (ms_pedsLoaded), invented.
- `population.h`: the special ped groups after the gangs (`POP_PED_GROUP_DEALERS`, `_SHOPKEEPERS`, `_OFFICE_WORKERS`,
  `_HUSBANDS`, `_WIVES`) and the special car groups (`POP_CAR_GROUP_BOATS` and the four car cheats'), invented. The
  car group 29 comments go, the name says it.
- streaming.cpp: `COP_LIST_BIKE` (gCopList's and gCopCarList's bike entry, after the levels) and
  `BEHIND_CAMERA_SECTORS` (DeleteRwObjectsBehindCamera's range), invented.
- Names already in main used where it's the same quantity: ModelIds.h's `MODEL_MALE01`, `MODEL_SPECIAL01`-`10`,
  `MODEL_CUTOBJ01`-`20`, `MODEL_CLOTHES01`-`MODEL_CLOTHES01_393`, `MODEL_TAXI`, `MODEL_CABBIE` and the five female street
  peds RemoveInappropriatePedModels drops; Game.h's `LEVEL_*` and `MAX_LEVELS` for the emergency services' lists;
  `POPCYCLE_TYPEGROUPS`, `MAX_PEDS_IN_PED_GROUP`, `MAX_CARS_IN_CAR_GROUP` and TxdStore.h's `TXDSTORE_SIZE`.

## Decided

- Streaming.h's `ms_NextPedToLoadFromGroup[18]` keeps its number with a comment: POPCYCLE_TYPEGROUPS is PopCycle.h's,
  which Streaming.h doesn't include (the definition in streaming.cpp uses the name).
- The timers (load times, the frame counter tests), the memory budget and the DVD image offsets stay bare: one use
  each, as Android writes them.
- `#define`s and existing enums only, no new includes. Same bytes.
