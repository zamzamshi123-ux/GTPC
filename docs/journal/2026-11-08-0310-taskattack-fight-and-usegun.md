# 2026-11-08: TaskAttack.cpp part 5, CTaskSimpleFight and CTaskSimpleUseGun

**Done:** 46 functions of `Game/Task/TaskAttack.cpp` (#254) match: 20 of `CTaskSimpleFight`'s 24 (constructor,
destructor and its deleting form, `GetTaskType`, `Clone`, `MakeAbortable`, `ControlFight`, `GetRange`,
`BeHitWhileBlocking`, `GetStrikeDamage`, `GetAvailableComboSet`, `SetPlayerMoveAnim`, `FightHitPed`, `FightHitObj`,
`FightSetUpCol`, `FindTargetOnGround`, `FinishMeleeAnimCB`, `GetComboType`, `StartAnim`, `ChooseAttackAI`), 19 of
`CTaskSimpleUseGun`'s 22 (all but `AimGun`, `ProcessPed` and the draft `SetMoveAnim`; `StartCountDown` from #1047 is
accepted at last), the five `CEventVehicleDamageWeapon` inline copies that `FightHitCar` emits and `CTaskSimpleDuck`'s
`StopAimGun` and `StopFireGun` copies that `CTaskSimpleUseGun::StartAnim` emits. Four are drafts:
`CTaskSimpleFight::FightHitCar` (left compiled, as it emits the inline copies), `ChooseAttackPlayer`, `FightStrike` and
`CTaskSimpleUseGun::SetMoveAnim`. Two labels are renamed to their Itanium names for the name check (`meleeLevels`, the
base of `m_aHitOffset`, and `CEventVehicleDamageWeapon__getId`).

**Learned:** PC's code is Android's with small differences that the asm shows: no haptics, `RemoveStanceAnims` called
with -4/4/8, `GetAvailableComboSet`'s early returns of `MCOMBO_UNARMED_1` (which also make its inlined copy in
`StartAnim` match), `FightHitObj`'s three `ObjectDamage` calls, an out-of-line `CWeaponInfo::GetAnimLoopStart`
(`sub_608f00`, among PedType.cpp's functions), `DoGunFlash`'s duration from a `.data` word and `FIRE_GUN_TWEAK_SHOTPOS_Z`
as a `static const float` in `.rdata`. A new inline in `Vector.h` (`Magnitude2DSqr`) again broke
`CAEPoliceScannerAudioEntity`'s code, so the `FightStrike` draft writes the 2D length out. Four findings are in
`docs/symptoms/` under this time's stamp.

**Decided:** `AimGun` (the `CTaskSimpleUseGun__TurnPedHandAndHead` label), both `ProcessPed`s and
`CTaskSimpleDuck::PassiveControlDuck`'s copy (61c3c0, which nothing in this file's code emits yet) stay in asm, as do
`sub_61C3B0`, `sub_61C460` and the inline copies at 62eb70-62ec50.

**Next:** `AimGun` needs the IK chain manager's `LookAt`/`PointArm`, `CPedIK::RotateTorsoForArm` and the point-gun
functions, the camera's `Find3rdPersonCamTargetVector` and a few `CPlayerPedData` members declared; the `ProcessPed`s
are 1920 and 3024 bytes of Android's code with the same kind of PC differences. The drafts' comments say what differs.
