# 2026-11-07: TaskCar.cpp's enter-car tasks (#31, part 3)

**Done:** `CTaskComplexEnterCar` and the seven enter-car classes of TaskCar.cpp: `CTaskComplexEnterCarAsDriver`,
`CTaskComplexEnterCarAsPassenger`, `CTaskComplexOpenDriverDoor`, `CTaskComplexOpenPassengerDoor`, `CTaskComplexDragPedFromCar`,
`CTaskComplexEnterCarAsDriverTimed` and `CTaskComplexEnterCarAsPassengerTimed`. 58 functions match, plus
`CTaskUtilityLineUpPedWithCar`'s scalar deleting destructor (`63a2e0`), which TaskCar.cpp emits. Six are drafts:
`CreateNextSubTask` (68 bytes off at the same size), `GetCameraAvoidVehicle` (block order) and the timed tasks'
`MakeAbortable` and `StopTimer` (CTaskTimer::Stop's subtraction). Builds on #970 and #987.

**Learned:** the `CTask_86E720`..`CTask_86E74C` and `CTask_86EAAC`..`CTask_86EB6C` labels are the two timed tasks and the five
enter-car subclasses (by constructor arguments, sizes and task types); `sub_63a300`, `sub_63a690`, `dummy_63AB70`,
`sub_63ab90`, `sub_63ac10`, `dummy_63AC80` and `sub_63acc0` are `GetTargetPos`, `GetCameraAvoidVehicle`,
`ComputeTargetDoorOppositeToFlag`, `SetVehicleFlags`, `PrepareVehicleForPedEnter`, `PreparePedForVehicleEnter` and
`CreateTaskUtilityLineUpPedWithCar` (Android's order, bodies and call sites); `CTask_86E7D0`, `CTask_86ECE4`, `CTask_86EDBC`,
`CTask_86EF80` and `CTask_86EFAC` are `CTaskComplexEnterBoatAsDriver`, `CTaskSimplePickUpBike`,
`CTaskSimpleCarWaitForDoorNotToBeInUse`, `CTaskComplexCarSlowBeDraggedOutAndStandUp` and `CTaskSimpleBikeJacked`; `sub_64ec90`..
`sub_64f070` are `CCarEnterExit`'s door and jack tests in Android's order, `sub_600e20` `AddTaskPrimaryMaybeInGroup`,
`sub_601bc0` `IsFriendlyWith`, `sub_5f7e40`/`sub_5f7f40` `CPedGroups::IsGroupLeader`/`AreInSameGroup`, `sub_6479b0`
`CTaskSimpleCarSetPedOut::PositionPedOutOfCollision` and `sub_56da80` `CPlayerInfo::SetLastTargetVehicle`. PC differs from
Android where the asm shows it: `GetCameraStickModifier` has no `CLOSE_DOOR_FROM_INSIDE` branch and takes rate times cap,
`BASE_GETIN_ALPHA` is a static in .data, the quick-jack branch of `CreateNextSubTask_AfterSimpleCarAlign` calls nothing,
`CTaskComplexDragPedFromCar::ControlSubTask` passes no ped, and `CreateNextSubTask`'s open-door case sorts the dragged ped as
`CreateNextSubTask_AfterSimpleCarAlign` does. Six findings are in `docs/symptoms/` (separate identical case bodies, an explicit
NULL, case order and registers, `*= -1.0f`, `<=` and `jnp`, and the timer subtraction).

**Decided:** declarations shared with open PRs are copied: #979/part 2's door tasks and `CTaskSimpleCarGetIn` in
`TaskCarAccessories.h`, #1007's `CTaskSimpleCarSlowDragPedOut` and `CTaskSimpleCarSetPedOut`, #963's `GetTaskDuck` and
`AddTaskPrimaryMaybeInGroup`, the taskattack branch's `HIGHIMPACT` anims and `CTaskComplexFallAndGetUp` constructor, and Android's
`CGameLogic` skip states. `sub_63DF80` (an unreferenced copy of `CPointRoute`'s copy constructor or `operator=`) stays in asm.

**Next:** `CTaskComplexEnterCarAsPassengerWait`, `CTaskComplexLeaveCarAsPassengerWait`, `CTaskComplexEnterBoatAsDriver`,
`CTaskComplexStealCar`, `CTaskSimpleCarDrive` and `sub_6455B0`..`sub_645770`; the drafts above.
