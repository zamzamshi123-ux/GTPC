# 2026-11-16: fm5, getters and member reads checked against libGTASA's inlined calls

**Done:** carried #2810's lever (the call line of each `DW_TAG_inlined_subroutine`) from invented locals to two more
forms: the tagged sites of `FAKEMATCH (#` in src/Game, and every matched game function's member reads. libGTASA's
r15c DWARF has `DW_AT_call_line` but no `DW_AT_call_column`, so the columns came from `lines.py --cols` where needed.

The scan (in fm5's scratch folder: scan.py, getters.py, mpmat.py) took each matched function's direct inlined calls
from libGTASA, nested inlines left out, and counted them by callee against the calls in our text. Where libGTASA
inlines a trivial getter (`return m_x;`, or GetMatrix) more often than our text calls it, and our text reads the
member itself, the read is a candidate. There were 39 candidates for trivial getters and 16 for `m_pMat`. Each was
checked against Android's text and, where it differed, against line-diff's pairing of our line with the call's line.
A missing entry is no evidence, since a CSE'd getter leaves none. So a member read was only changed where an entry is
on its line, or where Android's text has the getter.

**Tags removed (2, #2103):** both GetRandomTrueFalse sites.

- `CCarCtrl::ChoosePoliceCarModel` (421980): GetRandomTrueFalse is inlined at 2452 and the select's row is 2453:4. That
  is a statement one depth in, on the next line, so the original is an if/return and not Android's one-line
  `return ... ? 433 : 432;`. Ours is that if/return.
- `InteriorGroup_c::SetupHousePeds` (5965e0): GetRandomTrueFalse is at 1132 and the `4 -` select is at 1135:4, three
  lines on. So it isn't Android's `numPedsToCreate = 4 - ...` on one line, and our if/else stays. The exact layout
  between 1132 and 1135 isn't known.

**Untagged member reads put in the getter form (44 functions, all still exact):**

- **GetModelIndex.**
  - ProcessBoatControl (6dbce0) has three: libGTASA inlines it at 4842 and 5081, and Android has it at the third.
  - The others: CheckIfNewEntityNeedsScript, script8's taxi test, CObject::Init's SAM test, IsRoomForPedToLeaveCar and
    IsPathToDoorBlockedByVehicleCollisionModel.
- **GetTimeInMilliseconds.** PhonePickUpCB, AddPermanentShadow, StoreStaticShadow (two), UpdatePermanentShadows and
  CBulletTrace::Update.
- **GetCurrentTimeInPauseMode.** RenderFrontendSkinEdit, first read only: there is no entry at 236.
- **GetWeaponLockOnTarget.** PlayerWantsToAttack, ProcessGroupBehaviour and ComputeNearestLivingGroupPed.
- **GetWeaponState.** CTaskSimpleUseGun::ProcessPed and CTaskSimpleGangDriveBy::ProcessPed.
- **GetWeaponAmmoTotal.** KillPedOnFoot and DestroyCar.
- **One getter each.** GetWeaponType (LeaveCar::MakeAbortable), GetCurrentHeading (IsPlayerToQuitCarEnter),
  GetHealth (SwatRope::MakeAbortable), GetTimeStep (CopInCar, two), GetMapPadOneToPadTwo (CapturePad, two), GetPedState
  (CPed::ProcessControl), GetCharCreatedBy (PedIsReadyForConversation), GetVehicleType (darkel), GetBlurType (Idle) and
  IsStreamingDisabled / GetNumberModelsRequested (ScanSectorList, ScanBigBuildingList, StreamRadarSections).
- **GetLowLodDistanceScale.** CalculateFadingAtomicAlpha, added to VisibilityPlugins.cpp's file-local CRenderer with
  Renderer.h's body.
- **GetCollisionData.**
  - CVehicle::Shutdown.
  - CObject::Init, as Android's `CCollisionData *pColData = GetColModel().GetCollisionData();`. The DWARF's pColData is
    at 411.
- **GetMatrix for `m_pMat`.** FlyAIHeliToTarget_FixedOrientation, SlowCarDownForPedsSectorList (not at its
  GetATanOfXY, where Android has m_pMat too), TriggerDogFightMoves, SteerAICarWithPhysicsFollowPath_Racing,
  CPlayerInfo::Process, CVehicleSaveStructure::Construct, CCamera::Init (`m_cameraMatrix.SetScale`), both CHandObject
  and both CCutsceneObject functions, and VolumetricCloudsRender's vehicle arm. HandObject.cpp's comment said PC's
  GetMatrix would allocate. The bytes are the same either way, so that note is gone.

**Tagged (#2814, new):**

- `CTaskSimpleGunControl::ProcessPed`'s `m_eState`. GetWeaponState is inlined at 3743, and with the getter the function
  is 6 bytes off.
- The taxi test in `ProcessCommands1500To1599`. The DWARF declares TempID with the other IDs (4231) and inlines
  GetModelIndex once (4847), which is Android's `TempID = ...; if (TempID == 438 || TempID == 420)`. That form is 154-155
  bytes off.

**Tried, tags kept:**

- #1164: TakePhotograph's operator- and Magnitude are both at 2543, which is Android's form and still doesn't match.
- #2264: no route local, and GetSize is inlined once at 2239.
- #2012: triId is int32 in the DWARF.
- #2403: there is no inlined constructor at 1949, so the dead VecTarget leaves no entry.
- #1691: there is no bDoSound local.
- #454 (Ropes): DotProduct is inlined at 692. That is Android's text, which stays the asm's loser.
- #811: Android's LIB_KeyboardIsDown is mobile's.
- Dead flag blocks (#2721, #2730, #2751, #2739): a block folded away leaves no inlined entry. The DWARF's only
  const-0 local there is roadblocks' bPlaceOnSide, which is Android's.

**Not touched:** Camera.cpp, Automobile.cpp, WaterLevel.cpp (#287), audio, TaskPlayer, pickups' CPickup::Update (a
draft) and TaskCollisionResponse.

**Learned:** a member read the scan flags is a cheap check. Where libGTASA inlines the getter on the read's line, the
getter form gave the same bytes in 44 of the 46 functions tried. So most of these reads were never needed: they were
written that way, not bent to suit cl.
