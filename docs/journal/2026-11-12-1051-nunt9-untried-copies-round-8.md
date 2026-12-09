# 2026-11-12: Untried copies, round 8 (nunt9)

**Done:** re-ran the fixed copy sweep (nunt8's `sweep7.py`, `sweep7all.py` and `owner.py`, which index on the first byte
and so see `mov eax, [global]; ret` copies) over every untried game slot, against both `build/src` and
`build/src-nonmatching` objects, keeping only emitters no open PR (#1865, #1890, #1910, #1950) touches, and re-ran it
after #1962 landed. 13 functions match:

- AEVehicleAudioEntity.cpp (8): `CAESound::SetDoppler` (`4f4bf0`), `cTransmission::GetGearChangeUpVel`/`DownVel`
  (`4f4c10`, `4f4c20`), `cVehicleParams`' constructor (`4f4c30`), `GetTimeACStopped`/`GetACPlayPercentWhenStopped`
  (`4f4c80`, `4f4c90`), `CVehicle::GetGasPedal`/`GetBrakePedal` (`4f4cc0`, `4f4cd0`). All unique bytes, all already
  emitted; they are filed under AETwinLoopSoundManager.cpp, which #1865 touches, so the earlier rounds' slot-unit filter
  hid them.
- player.cpp (2): `CTaskComplexEnterBoatAsDriver::GetTargetVehicle` (`56da30`) and `CTaskComplexStealCar::GetTargetVehicle`
  (`56da40`). The draft `CPlayerInfo::Process` now reads the steal-car task's target through `CTaskComplexStealCar` as
  Android does (TaskCar.h has the getter now); the object then emits EnterBoat, StealCar, EnterCar in that order, and
  EnterCar's copy is script11.cpp's (`4700b0`).
- ClothesBuilder.cpp (1): `CStreaming::GetStreamingBuffer` (`5a4110`), once `PreInstanceClump` calls it as Android does.
- Main.cpp (1): Android's `TakeJPegPhoto` (`53d680`, between `RwGrabScreen` and `DoRWStuffStartOfFrame` as in Android),
  written `ms_bTakePhoto ? true : false` for the original's `test al, al; setne al`.
- EventHandler.cpp (1): `CEventHandlerHistory::GetStoredActiveEvent` moved to `4b8cb0` and `4bc460` renamed
  `CTaskComplexSeekEntity<CEntitySeekPosCalculator>::GetSeekEntity`: the object emits the first between `GetCurrentEvent`
  and `GetCurrentEventType`, the second just before `SetTargetRadius` (nunt7's lead).

**Learned:** try-func passes a relocated getter (`mov eax, offset X`) against a slot that loads a plain immediate
(symptom 1051), so global-load candidates need their label read by hand. Of the global-load copies the fix finds, the real
ones (`463710` script.cpp, `40f000` ColModel.cpp, `45b100` replay.cpp) are all in units open PRs touch: none taken.
`Process_DW_CamManCam` flips even on one plain declaration in `Vehicle.h` or `Transmission.h` (symptom 1052), which keeps
AEVehicleAudioEntity.cpp's `GetGearMaxVel` (`4f4c00`) and `GetCurrentGear` (`4f4cb0`) in asm. Un-gating PedFight.cpp's
draft `KillPedWithCar` for `SetHitByCar` (`5f0030`) needs PedIntelligence.h's NONMATCHING-only members, so it stays.

**Decided:** left, with the reason:
- Pools.cpp's run `54f690`-`54ff10`: nine identical SetIsFree/SetReference pairs and 16 identical `~CPool` copies, with
  GetIsFree before most pairs where ours emits it for two types; no order evidence for a permutation.
- `5fea00`/`5fea20` (PedIntelligence.cpp), `5dab80`-`5dac70` (PC_GrassRenderer's two ctor/dtor pairs), `4d1380`,
  `53c4f0`/`53c530`, `6c8df0`, `720f90`: generic bytes and the object's order or first definer don't single a name out.
- `4411b0` (`CWeapon::SetFirstPersonWeaponMode`'s bytes in gamelogic.cpp's run; gamelogic.cpp doesn't call it),
  `420800` (`CMaths::Max`, carctrl.cpp's run, busy), `5a4120` (`ms_streamingBufferSize << 12`: Android's
  `GetStreamingBufferSize` has no shift), `65b2f0` (Android's `CTaskTimer::AddTime` body in TaskFlee.cpp's run, but no
  TaskFlee call site to say where).
- `685720`: accepted as `CEventDamage::GetWeaponUsed`, but Events.cpp's object puts that name at `4abcd0` (between
  `GetInflictor` and `GetDamageApplied`) and TaskPlayer.cpp's draft object puts `CWeaponInfo::GetAnimGroup` there, which
  TaskAttack.cpp has at `61c110`. Untangling it means un-accepting a row.

**Next:** the busy units' global-load copies once their PRs land: `463710` (script.cpp's `GetShopLoaded`), `40f000`
(ColModel.cpp's `GetColModelPool`), `45b100` (replay.cpp's `GetEnterState`, where `CReplay::Update` reads the member).
Helpers: `/home/owner/.cache/gtasa-pc/helpers/nunt9/`.
