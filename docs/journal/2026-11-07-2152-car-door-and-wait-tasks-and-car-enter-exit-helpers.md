# #255 part 5: go-to-car-door, create-car, wait-for-ped tasks and the CCarEnterExit helpers

Building on #979, #991, #1007 and #1026 (parts 1 to 4), this takes the rest of `TaskCarAccessories.cpp`'s chunk, 56
functions, and matches 55: `CTaskComplexGoToCarDoorAndStandStill` (12), `CTaskSimpleCreateCarAndGetIn` (7),
`CTaskSimpleWaitUntilPedIsOutCar` (7), `CTaskSimpleWaitUntilPedIsInCar` (`CTask_86F0B8`, 7), `SayJacked` and
`SayJacking` (`sub_6497a0`, `sub_6497f0`), and the 21 functions from `64e4a0` to `64f110`, which are `TaskCarUtils.cpp`'s.

The functions after `CTaskSimpleCreateCarAndGetIn`'s deleting destructor are `CCarEnterExit`'s, in Android's order from
`ComputeDoorFlag` to `ComputeSlowJackedPed` (16 functions with the right signatures, and `sub_64e740` is what
`CTaskComplexGoToCarDoorAndStandStill` calls where Android calls `GetPositionToOpenCarDoor`), preceded by four of
`TaskCarUtils.cpp`'s inline copies: `CVehicleAnimGroup::RunSpecialLockedDoor`, `CVehicleAnimGroupData::RunSpecialLockedDoor`,
`CColPoint::SetPosition` and `CTaskComplexCarDrive::SetAsDriver`, all four listed by `try-func.py` for that file and
matching its compiled copies. They went into `src/Game/Task/TaskCarUtils.cpp`, so their rows in `config/functions.csv`
should move to that unit. The fifth copy, `sub_64e4b0`, is `CVehicleAnimGroupData::ComputeCriticalBlendTime`: only
`CTaskUtilityLineUpPedWithCar::ProcessPed` (`6513a0`, #256, untranslated) uses it, so it stays in asm until that's done.

What PC does differently from Android: `CreateNextSubTask` asks `CreateSubTask` for `TASK_FINISHED` (and has a
`TASK_SIMPLE_STAND_STILL` case), `CreateSubTask` returns from each case, `ControlSubTask` has no comparison of the old and
new target, `GetPositionToOpenCarDoor` multiplies by the whole matrix in the windscreen branch, negates with `* -1.0f`
on bikes and doesn't return early for them, `IsDriverDoorFlag` is two switches, `IsCarSlowJackRequired` has a front
right case for coaches and buses, `IsCarQuickJackPossible` tests the driver too, and `SayJacked`/`SayJacking` call `Say`
in each branch. Two FAKEMATCHes: `IsVehicleInRange`'s squares written y, x, z (#1037, as #454) and the unknowable flag at
the end of `IsCarQuickJackPossible` (#1038).

`CTaskComplexGoToCarDoorAndStandStill` and `CTaskSimpleWaitUntilPedIsOutCar`'s `__clone` and `__getId` labels got their
Itanium names as second labels (`config/link.txt` names the old ones). Headers copied from open branches: the go-to-door
class from #31's part-3 branch, `CTaskSimpleCreateCarAndGetIn` and `CTaskComplexFollowPointRoute` from #52's part-3
branch, `CCarEnterExit`'s declarations from #31's part-3 branch, `FindNodeClosestToCoors` from #174's part-2 branch.

Tried again without luck: the part-4 draft `CTaskComplexCarSlowBeDraggedOutAndStandUp::CreateNextSubTask` (`6488f0`).

Next: with this stack in, #255 has two functions left, that draft and `sub_64e4b0`, which comes with #256's `ProcessPed`.
