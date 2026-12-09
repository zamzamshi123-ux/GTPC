# 2026-11-07: TaskCar.cpp's driving tasks (#31, part)

**Done:** the last eight classes of TaskCar.cpp match, 71 functions: `CTaskComplexCarDrive`, `CTaskComplexCarDriveWander`,
`CTaskComplexCarDriveMission`, `CTaskComplexDriveToPoint`, `CTaskComplexDrivePointRoute`, `CTaskComplexEnterAnyCarAsDriver`,
`CTaskComplexShuffleSeats` and `CTaskSimpleCarSetTempAction`, each with its constructor, destructor, clone, type and every virtual
of its own, plus `CPointRoute`'s scalar deleting destructor (`sub_63CF70`). No drafts. The rest of the chunk is free.

**Learned:** PC's versions differ from Android's in small ways the asm shows: where Android returns `NULL`, PC calls
`CreateSubTask(TASK_FINISHED, pPed)` (`CreateSubTask` has a `TASK_FINISHED` case), `CTaskComplexCarDrive::CreateSubTaskCannotGetInCar`
goes through `CreateSubTask` too, `CTaskComplexShuffleSeats::CreateFirstSubTask` falls back to `CreateSubTask(TASK_NONE)`, Android's
`== true` tests are plain tests, and several `switch`es and `if`s are in another order or turned round. `CPointRoute` has a
destructor here, and `sub_63a040` (TaskBasic.cpp's chunk) is `CPointRoute::From`, called by the inline copy constructor.
`sub_6432a0` and `sub_6452c0` are the two `IsTargetBlocked`s (the second calls the first with the ped scanner's and the vehicle
scanner's lists and 16), and `GetCarToGoToCoorsAccurate` is `41d0e0` (it tests two missions and calls
`JoinCarWithRoadSystemGotoCoors`) and `StraightLine` `41cfb0`.

**Decided:** `CTaskComplexEnterCarAsDriver`'s constructor is defined in TaskCar.cpp but not accepted, as it belongs to the enter-car
classes, which are left for someone else: `CTaskComplexEnterAnyCarAsDriver::CreateFirstSubTask` inlines it, so its body has to be
there. `CEntityScanner` isn't declared yet, so its `MAX_NUM_ENTITIES` is written as 16 with a comment. Seven name-like labels
(`?clone@`, `?getId@`, `?controlVehicle@`, `__clone`, `__getId`) were renamed to Itanium names.

**Next:** the enter-car and leave-car classes and `CTaskSimpleCarDrive` (its `ProcessPed` is 0x9b0 bytes).
