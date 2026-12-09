# asm3: the asm-stub leads asm0/asm1/asm2 left, and Pad.cpp's 509860-509a20 run

**Done.** 15 stubs match:

- Leads that were blocked by symbol counts: CPed::IsWearingGoggles (479d10, declared in Ped.h, inline in script13.cpp),
  CPlayerPed::MovementDisabledBecauseOfTargeting (609dd0), CGameLogic::Disable2ndControllerForDebug (441420, PC's body is
  IsCoopGameGoingOn's where Android's returns true), CTimeCycle::GetLightsOnGroundBrightness (49d210, declared in
  TimeCycle.h, inline in trafficlights.cpp, whose DisplayActualLight now uses it as Android does, same bytes),
  CAnimBlendSequence::IsFlagSet/HasBoneTag (4ce880/4ce8a0, Android's bodies) and CAnimBlendAssociation::IsFlagSet
  (4ce910). The room came from dropping invented flag getters for Android's IsFlagSet calls (symptom 2353); the Stats and
  PedGroup pads are re-tuned.
- CTaskSimpleUseGun::IsLineOfSightBlocked (61c250): it returns `bool8`, as its copy returns the byte unconverted and
  CTaskSimpleGunControl::ProcessPed converts it to bool (asm2 had tried making the member bool).
- Copies our objects already emit: CPedGroupMembership::SetPedGroup (5f6420, PedGroup.cpp, right before the
  DefaultTaskAllocator constructor as in our object), CStreaming::EnableStreaming (463520) and CPhysical::GetMatrix
  const (463400), script.cpp's; CTheScripts::ReadUInt16FromScript/ReadInt16FromScript (463460/463470, the same bytes):
  script.h now defines them in Android's order, and the object writes the copies in definition order, which then fits the
  slots between ReadInt32 and ReadInt8. CTaskSimpleUseGun::GetWeaponInfo/GetIsFiring (509940/509950): Camera.cpp's run,
  where Camera.cpp's drafts write them in this order with SetUpForCameraFire (509970) after; accepted from TaskAttack.cpp
  and PlayerPed.cpp, which emit the same bytes.

**Pad.cpp's 509860-509a20 run is Camera.cpp's**, between its accepted copies (functions.csv files it under Pad.cpp).
Most of it only comes out of Camera.cpp's drafts (build/src-nonmatching): RightShoulder2JustDown 509820,
GetAmountWheelMoved 509870 (the global read is b73420, not ms_lodDistScale's 5099b0), CWeapon::GetWeaponState 5098c0,
SetUpForCameraFire 509970, CTaskComplexProstituteSolicit::IsInSexCamMode 509a00, CCamera::GetGaitSway 5097e0.
509880/509890 are CPad::DisableControlsCamera/EnableControlsCamera (Android's Pad.h members), which Camera.cpp has as
static free functions. 5098f0 has CPed::GetCurrentHeading's bytes, but nothing of ours uses it in Camera.cpp. Left:
Camera.cpp is held by an open PR and its edits need the maintainer.

**Left:** 5feca0 has no Android name (Android reads m_iDecisionMakerTypeInGroup directly). 608f20 GetAnimLoopEnd: only
TaskAttack.cpp's gated ProcessPed draft emits it, and it sits in PlayerPed.cpp's run next to GetAnimLoopStart, so
PC's PlayerPed.cpp probably read both through the getters somewhere; not placed.
