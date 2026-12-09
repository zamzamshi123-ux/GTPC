# 2026-11-07: TaskGangs.cpp's first six classes

**Done:** part of #259. `CTaskComplexTrackEntity`, `CTaskGangHassleVehicle`, `CTaskGangHasslePed`, `CTaskComplexStareAtPed`,
`CTaskSimpleDoHandSignal` and `CTaskComplexSignalAtPed` from Android's source: 51 of their 54 functions match, two are drafts
(`CTaskComplexTrackEntity::CalcTargetPos`, an epilogue's scheduling; `CTaskSimpleDoHandSignal::ProcessPed`, duplicated
`return false` epilogues) and `CTaskGangHassleVehicle::ControlSubTask` stays in asm. Five functions of the released part of
#258 (TaskFlee.cpp's chunk, but TaskGangs.cpp's code) came along because they inline or have their registers known by mine:
`CTaskSimpleGoToPointFine::SetTargetPos` and `SetMoveRatio`, and `CTaskComplexGangLeader::GetDrinkAnim`, `GetSmokeAnim` and
`GetRandomGangAmbientAnim`.

**Learned:** the PC classes are Android's but for small things the asm shows: `CTaskGangHassleVehicle` keeps Android's
`enum { ... } PartnerType_e;` as a member at 0xc, `CTaskComplexSignalAtPed::Clone` passes `m_initialPause` (Android passes 0),
and the gang tasks' `switch`es on a slot or a hassle type are `if` chains. `TrackEntity::ControlSubTask` only matched once
`SetTargetPos` was defined above it, as it uses `ecx` after the call. Symptoms: the negated random span and the seek radii at
`86fc28`.

**Decided:** `CTaskGangHassleVehicle::ControlSubTask` (`6637c0`, 0x9e0 bytes) needs `CTaskSimpleFight` as a stack local with its
members, `CTaskSimpleShakeFist`'s constructor, `CCollision::ProcessColModels` and `CWorld::m_aTempColPts`, which only open pull
requests declare (#947, #924, #952), so it waits for them rather than copying three contested headers here.

**Next:** that `ControlSubTask`, then the rest of #259: `CTaskGoToVehicleAndLean`, `CTaskLeanOnVehicle`, `CTaskComplexPassObject`,
`CTaskComplexGangJoinRespond`, `CTaskComplexProstituteSolicit`, the class at vtable `86fbb4`, and the GangLeader/GangFollower and
GoToPointFine functions filed under #258 and #259.
