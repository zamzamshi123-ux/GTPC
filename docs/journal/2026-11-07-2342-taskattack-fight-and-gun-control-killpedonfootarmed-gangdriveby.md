# 2026-11-07: TaskAttack.cpp, the fighting and gun control tasks, CTaskComplexKillPedOnFootArmed and the gang drive-by

**Done:** part 4 of #254, building on #982, #1000 and #1015. Of the 52 functions claimed, 38 match:
`CTaskSimpleFightingControl` (7 of 8), `CTaskSimpleGunControl` (all 8, with `ChangeFiringTask` at `61f5e0`),
`CTaskComplexKillPedOnFootArmed` (10 of 12, with `IsPedInLeaderFiringLine` at `621300`, `LineOfSightClearForAttack` at
`621500` and `CreateSubTask` at `626fc0`) and `CTaskSimpleGangDriveBy` (13 of 14, with `LineOfSightClearForAttack` at
`621b10`). Four are drafts: `CTaskSimpleFightingControl::MakeAbortable` (register allocation only),
`CTaskComplexKillPedOnFootArmed::ControlSubTask` (a zero register and 4 bytes of frame),
`CTaskComplexKillPedOnFootArmed::CreateNextSubTask` (36 bytes short: the original threads the move-in-closer flag into
each case) and `CTaskSimpleGangDriveBy::LookForTarget` (edi pushed later, so every slot is 4 bytes off). The 10 functions
before `CTaskSimpleFight` stay in asm: `CEventVehicleDamageWeapon`'s five inline copies are only emitted by
`CTaskSimpleFight::FightHitCar`, `61c3c0`/`61c3d0`/`61c420` are `CTaskSimpleDuck`'s `PassiveControlDuck`, `StopAimGun` and
`StopFireGun`, only emitted by `CTaskSimpleUseGun`'s `StartAnim` (`624f30`), and `61c3b0`/`61c460` have no callers and
nothing to place them with.

**Learned:**
- `CTaskSimpleUseGun::StartCountDown` (`sub_61E160`) is inlined by the gun control task, so its body is defined here (it
  matches as an `if`/`else` that assigns the member in each arm) but left to whoever takes `CTaskSimpleUseGun`, like
  `CTaskSimpleFight::GetRange`. `requirePistolWhip???` at `61c5e0` is `CTaskSimpleFight::ControlFight`.
- PC's UseGun keeps `m_bBlockedLOS` as a byte (the gun control task converts it with `setne`), the gang drive-by's gun
  flash duration is a `uint16` global (`unk_8d2e90`, 250) that Android doesn't have.
- Four new symptoms (`docs/symptoms/2026-11-07-2342-*`): a divide then a multiply by constants that folds, a member stored
  and loaded back as a conversion's temporary, a chained assignment's store order, and the ignored cover coordinates.
- What else worked: `!(a > b)` where the asm has `test ah, 41h; je` (decompiling.md's measured table has it), `nCommand =
  ...` before the other statements of a case, a `TASK_FINISHED` case in `CreateSubTask`/`CreateNextSubTask` where the
  compare tree's split shows one, Android's three copies of the drive-by's default body for its jump table, `cmp ebp, [mem]`
  meaning the ped is on the left of `==`, and the early-return form of `IsPedInLeaderFiringLine` to keep its pushes in the
  prologue.

**Decided:**
- Labels renamed across `asm/` to Itanium names: `CTaskSimpleFightCtrl`'s and `CTaskSimpleGunCtrl`'s (the alias rows of
  `TaskEmergencyServices` and `TaskThreatResponse` that pointed at the gun control constructor went with them),
  `requirePistolWhip???` (ControlFight) and `nTime` (`CTaskSimpleStandStill::ms_iStandStillTime`, as #52's branches do).
- Header lines other open PRs also add were copied from them (`Ped.h`, `PedIntelligence.h`, `player.h`, `Weapon.h`,
  `TaskBasic.h`, `cover.h`, `AnimManager.h`, `TaskTypes.h`).

**Next:** still free in #254: the 10 functions before `CTaskSimpleFight` (they come with `CTaskSimpleFight` and
`CTaskSimpleUseGun`), `CTaskSimpleFight`, `CTaskSimpleUseGun` and the inline copies at 62eb70–62ec50. The four drafts'
comments list what was tried.
