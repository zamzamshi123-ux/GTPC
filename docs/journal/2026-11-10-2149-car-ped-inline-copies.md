# 2026-11-10: TaskCarAccessories.cpp's, PedIntelligence.cpp's and carai.cpp's inline copies

**Done:** 11 `sub_` copies, accepted with no source change (#31, #240, #23):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 6455b0 | `?ComputeProcessDoorTimes@CVehicleAnimGroup@@QAEXHAAM0@Z` | `Game/Task/TaskCarAccessories.cpp` | `CTaskComplexGoToCarDoorAndStandStill__ctor` (645780), `Game/Task/TaskCarAccessories.cpp` |
| 645600 | `?ComputeAnimDoorOffsets@CVehicleAnimGroupData@@SA?AVCVector@@HH@Z` | `Game/Task/TaskCarAccessories.cpp` | `CTaskComplexGoToCarDoorAndStandStill__ctor` (645780), `Game/Task/TaskCarAccessories.cpp` |
| 645660 | `?DoCloseDoorAfterGettingOut@CVehicleAnimGroupData@@SA_NH@Z` | `Game/Task/TaskCarAccessories.cpp` | `CTaskComplexGoToCarDoorAndStandStill__ctor` (645780), `Game/Task/TaskCarAccessories.cpp` |
| 645680 | `?DoCloseDoorAfterGettingIn@CVehicleAnimGroupData@@SA_NH@Z` | `Game/Task/TaskCarAccessories.cpp` | `CTaskComplexGoToCarDoorAndStandStill__ctor` (645780), `Game/Task/TaskCarAccessories.cpp` |
| 6456a0 | `?DoOpenDoorBeforeGettingIn@CVehicleAnimGroupData@@SA_NH@Z` | `Game/Task/TaskCarAccessories.cpp` | `CTaskComplexGoToCarDoorAndStandStill__ctor` (645780), `Game/Task/TaskCarAccessories.cpp` |
| 5febe0 | `??0CMentalState@@QAE@XZ` | `Game/Peds/PedIntelligence.cpp` | `CEventPedCollisionWithPlayer__ctor` (5fed40), `Game/Peds/PedIntelligence.cpp` |
| 5fece0 | `?FindTaskEventResponseByType@CPedIntelligence@@QBEPAVCTask@@H@Z` | `Game/Peds/PedIntelligence.cpp` | `CEventPedCollisionWithPlayer__ctor` (5fed40), `Game/Peds/PedIntelligence.cpp` |
| 5fed10 | `?FindTaskDefaultByType@CPedIntelligence@@QBEPAVCTask@@H@Z` | `Game/Peds/PedIntelligence.cpp` | `CEventPedCollisionWithPlayer__ctor` (5fed40), `Game/Peds/PedIntelligence.cpp` |
| 41be90 | `?AddTaskPrimary@CPedIntelligence@@QAEXPAVCTask@@_N@Z` | `Game/Control/carai.cpp` | `ZN6CCarAI21AddPoliceCarOccupantsEP8CVehicleb` (41c070), `Game/Control/carai.cpp` |
| 41beb0 | `?AddTaskDefault@CPedIntelligence@@QAEXPAVCTask@@_N@Z` | `Game/Control/carai.cpp` | `ZN6CCarAI21AddPoliceCarOccupantsEP8CVehicleb` (41c070), `Game/Control/carai.cpp` |
| 5e95e0 | `?ComputeAttractTime@CPedAttractor@@IBEXH_NAAM@Z` | `Game/Peds/PedAttractor.cpp` | `ZNK20CPedShelterAttractor15IsAtHeadOfQueueEP4CPed` (5e9680), `Game/Peds/PedAttractor.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are: each is in a run of inline copies right before (or among) the functions of the file whose object emits it in our build, which is where each file's copies are in this exe; Android's source of that file calls it; and it's the copy that object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes.
