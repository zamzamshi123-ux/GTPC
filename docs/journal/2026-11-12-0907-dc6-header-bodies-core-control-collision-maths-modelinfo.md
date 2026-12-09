# Header bodies for copies in Core, Control, Collision, Maths and ModelInfo (dc6)

**Done:** ran dc3's similarity sweep over the still-asm slots of those folders (not matched, not rewritten, not in an open
PR), with the original's call targets and absolute addresses masked, both against every object and against the objects
whose matched code is either side of the slot. 5 copies match by their header body, config rows only:

- `CEntity::TreatAsPlayerForCollisions` (541f70, Physical.cpp's run, between `CTimer::SetTimeStep` and
  `SetCollisionProcessed`; Automobile.cpp's alias already pointed at it): `GetStatus() == STATUS_PLAYER ? true : false`.
- `CEntity::IsInArea` (407020, streaming.cpp's run, its only user): `? true : false`.
- `CPad::IsDisabled` (43e140, entryexits.cpp's run, between `CCamera::operator RwCamera *` and `DisableControlsPedCode`):
  `!= 0 ? true : false`.
- `CEntity::GetNumLodChildren` and `GetNumLodChildrenRendered` (553110, 553150, Renderer.cpp's run, next to the other LOD
  getters): `int32` returns, as Android's.

**Learned:** see symptom 0907. The plain ternary on `TreatAsPlayerForCollisions` moves `ProcessCollisionSectorList` by 580
bytes; reading the status through `GetStatus()` inside it keeps both.

**Decided:** left
- `49caaf` (stuntjump.cpp): from `49cab0` it's `CPool<CStuntJump>`'s deleting destructor byte for byte, but the slot starts
  with a `push ecx` that follows `CStuntJumpManager::Init` (dual, SecuROM-rewritten), so the row's boundary is the crack's,
  not ours to move.
- `509880`/`509890` (Camera.cpp's run): Android's `CPad::DisableControlsCamera`/`EnableControlsCamera`; Pad.h would gain
  two declarations, which flips `Process_DW_CamManCam` (symptom 0805), and only the CamControl draft calls them.
- `53d550`-`53d570`: `CTimeCycle::SetFogRed/Green/Blue`, which nunt4 found flip CamManCam too.
- `438400` (cheat.cpp): Android's `CVehicle::SetCarDoorLocks`, not declared in our Vehicle.h, which Camera.cpp includes.
- `492c80` (bit 8 of `CWeaponInfo::m_nFlags`) and the other short getters the sweep found only in unrelated objects:
  no declared getter fits them.
- the Placeable.cpp/Pools.cpp `CPool` destructor slots and other exact-byte copies with several names: dc2's process,
  not a header body.

**Next:** nothing more in these folders comes out of a body change alone; what's left needs new declarations.
