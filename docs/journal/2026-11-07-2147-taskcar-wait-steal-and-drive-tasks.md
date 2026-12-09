# 2026-11-07: TaskCar.cpp's wait, boat, steal-car and CTaskSimpleCarDrive tasks (#31, part 4)

**Done:** the rest of TaskCar.cpp: `CTaskComplexEnterCarAsPassengerWait` (`CTask_86E778`), `CTaskComplexLeaveCarAsPassengerWait`
(`CTask_86E7A4`), `CTaskComplexEnterBoatAsDriver` (`CTask_86E7D0`), `CTaskComplexStealCar` (`CTask_86E7FC`) and
`CTaskSimpleCarDrive`. 38 functions of the four complex tasks and 19 of `CTaskSimpleCarDrive` match, `ProcessPed` (0x9b0
bytes) among them; `ProcessArmBopping` is a draft (`tapAnimId` and `pArmAnim` in each other's registers). With #1020's
`TaskTimer.h` (`GetTimeElapsed` tests `m_bIsActive`), #1010's four timed-task drafts (`63ae60`, `63aff0`, `63b120`, `63b2e0`)
match too and are accepted here. Builds on #970, #987 and #1010.

**Learned:** the placeholders are, by Android's order, bodies and call sites: `sub_6408d0`, `sub_640be0`, `sub_63b6c0` and
`sub_640f30` the four tasks' `CreateSubTask`s, `sub_63b500` and `sub_63b540` `GetNextPassengerToLeave` and
`SetPedInZerothPassengerSeat`, `sub_63C640`, `sub_63C8B0`, `dummy_63C8E0`, `dummy_63C8F0` and `sub_63c900`
`CTaskSimpleCarDrive`'s inline `AbortIK`, `GetPedsBopInfo`, `IsBopping`, `StopBopping` and `UpdateBopping` (out-of-line copies
of inlines, also inlined at their call sites), `sub_642700` `StartAnimDoorCloseRolling`, `sub_642760` `StartBopping`,
`sub_6428c0` `ProcessHeadBopping`; `CTask_86F018`, `CTask_86F044` and `CTask_86F0B8` are `CTaskComplexGoToBoatSteeringWheel`,
`CTaskComplexGetOnBoatSeat` and `CTaskSimpleWaitUntilPedIsInCar` (by task type). `CEventCarUndriveable__*` is
`CEventCarUpsideDown`. PC's `ProcessPed` follows Android closely: the upside-down counter adds
`GetTimeElapsedInMilliseconds`, and the pad tests compare against `0.0f`. Several of Android's ternaries in call arguments
had to be `if`/`else` (cl makes them branchless), its `== true` tests plain tests, and its `>= 996`/`<= 4` random tests
`> 995`/`< 5`. Two findings are in `docs/symptoms/` (shared case labels; a NULL store before an `if`).

**Decided:** `sub_6455B0`..`sub_645770` (16 functions) stay in asm: they're out-of-line copies of inlines placed before
TaskCarAccessories.cpp's first function (`CVehicleAnimGroup`'s getters, `CTaskSimpleGoToPoint`'s target update called from
TaskCarAccessories/TaskGoTo code, accessors), not TaskCar.cpp code. Declarations copied from open PRs: #27's
`CAutoPilot` mission and temp-action enums, #1007's seven `CPed` vehicle methods (with `SetPedPositionInCar`), #259's
`miCjCiggy`, and #1020's `TaskTimer.h`. New: four TaskCarAccessories classes (auto-driver, boat steering wheel, boat seat,
wait-until-in-car), `CTaskComplexCarDriveMissionFleeScene`, seven task types, five anim ids, `CVehicle::CanPedLeanOut`,
`CTaskSimpleCarSetPedOut::SetIsFallingOutOfCar` and `CTaskUtilityLineUpPedWithCar`'s two getters.

**Next:** `ProcessArmBopping`'s register swap; the 16 trailing inline copies belong with whichever file defines them.
