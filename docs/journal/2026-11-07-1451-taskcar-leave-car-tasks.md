# 2026-11-07: TaskCar.cpp's leave-car tasks (#31, part 2)

**Done:** the leave-car classes of TaskCar.cpp match, 64 functions with no drafts: `CTaskComplexLeaveCar` (with its
`CreateSubTask`, `PrepareVehicleForPedExit`, `PreparePedForVehicleExit`, `ComputeTargetDoor` and
`CreateTaskUtilityLineUpPedWithCar`), `CTaskComplexLeaveBoat`, `CTaskComplexLeaveCarAndDie`, `CTaskComplexLeaveAnyCar`,
`CTaskComplexLeaveCarAndWander`, `CTaskComplexLeaveCarAndFlee` and `CTaskComplexScreamInCarThenLeave`, including the copies at
`4211c0`..`421270` (carctrl.cpp's range) and `62f1a0`..`62f270` (TaskBasic.cpp's range), which TaskCar.cpp emits too. Builds on
#970 (part 1).

**Learned:** the label `CTaskComplexGetOffBoat` is Android's `CTaskComplexLeaveBoat` (type 716, constructed by
`CTaskComplexLeaveCar::CreateSubTask`); its labels and the name-like ones of the other classes were renamed to Itanium names.
`CTask_86ED98`, `CTask_86EDBC` and `CTask_86EE94` are `CTaskSimpleCarWaitToSlowDown`, `CTaskSimpleCarWaitForDoorNotToBeInUse` and
`CTaskSimpleCarForcePedOut`; `sub_64e550` is `CCarEnterExit::ComputeDoorFlag`, `sub_64ee10` `CarHasDoorToClose`, `sub_646cf0`
`CheckDoorsFreeOfPeds`, `dummy_6D3020` `CVehicle::SetGettingOutFlags`, `sub_6d1bd0` `CVehicle::IsPassenger`, `sub_5dfd90`
`CPed::SetRadioStation` and `sub_4f5ba0` `CAEVehicleAudioEntity::PlayerAboutToExitVehicleAsDriver`, all from their call sites.
PC differs from Android where the asm shows it: `CreateSubTask(TASK_FINISHED)` where Android returns `NULL` (and cases for
`TASK_SIMPLE_DIE` and `TASK_SIMPLE_PAUSE`), the subtask's abort result returned as it is, `CTaskComplexLeaveCarAndDie` storing the
ped state without `SetPedState`, `CreateFirstSubTask` printing "CTaskComplexLeaveCar - ped not in car", and `CreateSubTask`
inlined four times there but called elsewhere. Three findings are in `docs/symptoms/` (case placement and tail merging, a flag
threaded through a switch, a NULL case that moves a switch's split).

**Decided:** two FAKEMATCH issues: #983 (`CTaskComplexLeaveCar::CreateNextSubTask`'s door switch and case order) and #984 (two
`||` split into branches). `CTaskComplexLeaveCarAndDie`'s declaration is #969's, copied exactly, as are its `CTaskSimpleDie`
family in `TaskBasic.h` and its `AnimManager.h`. `CPed` names `CTaskComplexLeaveCarAndDie` a friend for its direct store to
`m_nPedState`. The inline copies at `62f280`..`62f2d0` and `421280`..`4212c0` aren't leave-car code and stay in asm.

**Next:** `CTaskSimpleCarDrive` (its `ProcessPed` is 0x9b0 bytes), `CTaskComplexEnterCar` and the enter-car classes, and
`sub_6455B0`..`sub_645770`.
