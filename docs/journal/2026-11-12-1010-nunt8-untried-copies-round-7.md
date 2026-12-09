# Untried copies, round 7 (nunt8)

**Done:** re-listed the still-asm game slots of units no open PR touches (#1865, #1890, #1910, #1950 were open; #1959 had
merged) and whose last claims were released, mostly the units rounds 5-6 skipped as busy (Events/EventHandler, Task*,
Pad, Entity). The windowless sweep missed copies with a relocation in their first bytes (symptom 1008); with that fixed,
plus a run-owner listing (`owner.py`) and reading Android's source for each slot's neighbours, 16 functions match:

- Events.cpp (2) and EventHandler.cpp (1): `CEventDamage::GetInflictor` (4abcc0), emitted once `IsSameEventForAI` reads
  `pOther` through Android's `GetInflictor()`/`GetWeaponUsed()`; `CEventAcquaintancePed::GetAcquaintancePed` (4abd00), from
  the draft `CInformGroupEventQueue::Add` compiled in the matching build; `CPedIntelligence::GetTaskDefault` (4b85f0), placed
  by elimination among the three `[ecx+14h]` names.
- AERadioTrackManager.cpp (5): `CTimer::GetCurrentTimeInPauseMode` (4e7f40), `CClock::GetGameClockMonths`/`Days`
  (4e7ee0, 4e7ef0), and `CAERadioTrackManager`'s inline constructor and destructor (4e7f00, 4e7f10), which come out once the
  file defines `CAERadioTrackManager AERadioTrackManager;` as Android does.
- Task files (5): TaskBasic.cpp's `CTaskSimpleWaitForBus::GetBus` (62ebf0, beside `CollectBusFare`), TaskCar.cpp's
  `CTaskComplexGoToPointAndStandStill::GetTarget` (63a030), and three from drafts compiled in the matching build:
  TaskPolice.cpp's `CLoadMonitor::IsAmbientCrimeEnabled` (68b610, `CTaskComplexKillCriminal::CreateFirstSubTask`),
  TaskSecondary.cpp's `CTaskSimpleFacial::GetFacialType` (690b00, `CTaskComplexFacial::ControlSubTask`), TaskPlayer.cpp's
  `CTaskSimpleFight::GetCurrentCommand` (685740, `CTaskSimplePlayerOnFoot::PlayerControlFighter`).
- garages.cpp (3): `CPad::DisableControlsGarages`/`EnableControlsGarages` (446f70, 446f80, already emitted) and
  `CVehicle::SetBodyDirtLevel` (447020), once garages.cpp calls the member as Android does instead of its own
  pointer-offset helper.

**Learned:** `Process_DW_CamManCam` (51b120) flips on an added inline in a header Camera.cpp reads, not on a count
(symptom 1009). That keeps out CPedIntelligence's `GetNumEventsInQueue` (4abe80), `IsPedStuckInAir` (4abef0) and
`GetTaskSecondarySay` (4b8600), which Events.cpp/EventHandler.cpp emit when they call Android's wrappers, and
`CAnimBlendSequence::IsFlagSet`/`HasBoneTag` (4ce880, 4ce8a0): with Android's `IsFlagSet` written `? true : false` and
`HasBoneTag()` as `IsFlagSet(SEQ_HAS_BONETAG)`, AnimBlendAssociation.cpp emits both copies byte for byte.

**Decided:** left `4abcd0` (`[ecx+1Ch]` between `GetInflictor` and `GetDamageApplied`: Events.cpp's `GetWeaponUsed`, but
#1943 accepted that name at `685720` in TaskPlayer.cpp's run, filed under TaskPartner.cpp, which an open PR touches);
`4dc170` (AEDataStream.cpp's `operator==(REFGUID, REFGUID)`, which it emits in the original's order when `QueryInterface`
compares with `==`, but an open PR touches AEDataStream's config); `5b32e0` (`CBaseModelInfo::SetDynamicIndex`, used by
Android's `CObjectData::Initialise`, which Android has in FileLoader_overlay.cpp and we have in ObjectData.cpp);
`53ed40`/`53ed50` (`CMousePointerStateHelper::GetLeftAndRightInverted`/`GetUpAndDownInverted` by their bytes, but Android
only declares them and nothing calls them); `68b5f0`/`68b600`/`61c3b0` (`!bit` getters of byte 0x10 with no Android match);
the PedIntelligence.cpp run's `5fea00`/`5fea20` (as nunt3 decided).
