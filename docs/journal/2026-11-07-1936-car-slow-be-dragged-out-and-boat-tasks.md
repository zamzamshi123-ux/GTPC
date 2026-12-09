# #255 part 4: slow-be-dragged-out, bike-jacked, fall-out, auto-driver and boat tasks

Building on #979, #991 and #1007 (parts 1 to 3), this takes the next seven classes of `TaskCarAccessories.cpp`, 69
functions: `CTaskComplexCarSlowBeDraggedOut`, `CTaskComplexCarSlowBeDraggedOutAndStandUp` (`CTask_86EF80`),
`CTaskSimpleBikeJacked` (`CTask_86EFAC`), `CTaskSimpleCarFallOut` (`CTask_86EFD0`), `CTaskSimpleSetPedAsAutoDriver`,
`CTaskComplexGoToBoatSteeringWheel` (`CTask_86F018`) and `CTaskComplexGetOnBoatSeat` (`CTask_86F044`). 68 match and one
is a draft.

Most matched with Android's code as it is. What PC does differently: the two complex tasks' `CreateSubTask`s have a
`TASK_FINISHED` case, and their `CreateNextSubTask`s ask for it where Android leaves NULL (two more cases in
`CTaskComplexCarSlowBeDraggedOut`'s, one more in the steering-wheel task's); `CTaskSimpleCarFallOut::ProcessPed` has the
in-vehicle branch first; and `CreateFirstSubTask` of the stand-up task compares `pPed == FindPlayerPed(0)`.
`CTaskComplexCarSlowBeDraggedOutAndStandUp::CreateNextSubTask` is understood (death tested first, inlined
`CreateSubTask(TASK_FINISHED)` calls giving the get-up task's EH state 8, as the decompiling.md row on
`CTaskComplexFollowLeaderInFormation` describes), but its switch's block layout doesn't come out the same, so it's a draft.

Names from Android by position and callers: `sub_648520` is `CreateTaskUtilityLineUpPedWithCar`, `sub_6485F0`
`PreparePedForVehicleExit`, `sub_64c6a0` `CreateSubTask` (all called from `CreateFirstSubTask` and `CreateNextSubTask`
in Android's order), `sub_648710` the stand-up task's `CreateSubTask`, `dummy_648E90` / `sub_64cce0` / `sub_648ee0`
the fall-out task's `ComputeAnimID`, `StartAnim` and `FinishAnimFallOutCB`, and `sub_649160` / `sub_64cda0` the
steering-wheel task's `ComputeTargetPos` and `CreateSubTask`. Two callees were declared from Android at their call
sites: `sub_4f5ba0` as `CAEVehicleAudioEntity::PlayerAboutToExitVehicleAsDriver` and `sub_5dfd90` as
`CPed::SetRadioStation`, as #31's part-2 branch declares them. `CTaskSimpleSetPedAsAutoDriver__clone` and `__getId` were
renamed to their Itanium names across `asm/`, as they failed the name check.

Next: the rest of #255, `CTaskComplexGoToCarDoorAndStandStill`, `CTaskSimpleCreateCarAndGetIn`,
`CTaskSimpleWaitUntilPedIsOutCar`, `CTaskSimpleWaitUntilPedIsInCar` (`CTask_86F0B8`) and the `sub_`s after them.
