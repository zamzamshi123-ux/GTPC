# Untried copies by unique bytes in their emitter's run (dc2, second batch)

**Done:** after #1945, compared every still-asm slot of my area with every function COMDAT of every object (relocations
masked) and kept the names one object emits first whose bytes fit exactly one still-asm slot within 0x600 of it, in that
object's run. 10 match, config rows only:

- script9.cpp `CPlayerPed::SetDisablePlayerSprint` (`492c90`), script13.cpp `CCamera::CVehicleCamTweak::Reset` and `Set`
  (`479cd0`, `479cf0`; Camera.cpp emits them too, later), script11.cpp `CPhysical::SetTurnSpeed` (`470010`, next to
  `GetTurnSpeed` at `470030`), script.cpp `CVector::Set(float, float, float)` (`463340`).
- Collision.cpp `CColPoint::GetDataA` and `GetDataB` (`411bd0`, `411c30`), ModelInfo.cpp `CStore<C2dEffect, 100>::Init`
  (`4c5ff0`), Camera.cpp `CPedModelInfo::GetHitColModel` (`5098b0`) and `CTaskSimpleArrestPed::GetTargetPed` (`5099d0`).

**Learned:** Camera.cpp's `CPed::GetCurrentHeading`, `CTaskSimpleUseGun::GetWeaponInfo` and `GetIsFiring` copies (`5098f0`,
`509940`, `509950`) only come from drafts (`Process_FollowPed_SA`, `Process_AimWeapon`, `CamControl`), large Camera.cpp
functions, so they stay in asm.

**Decided:** left `446f70`/`446f80` (garages.cpp's `CPad::DisableControlsGarages`/`EnableControlsGarages`, filed under #42,
which is zsrv's), `4e7f50` (zsrv took it minutes before), and the two bare `ret`s `509a10`/`509a20`, where Camera.obj has one
empty destructor (`~CIdleCam`) for two slots.
