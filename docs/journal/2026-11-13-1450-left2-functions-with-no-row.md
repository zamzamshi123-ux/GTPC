# 2026-11-13: functions with no row, second pass (left2)

**Done.** From the 243 game functions that had no row at all (Camera.cpp's skipped):
- CCarAI's TellCarToRamOtherCar, TellCarToBlockOtherCar, TellCarToFollowOtherCar, FindPoliceCarMissionForWantedLevel,
  FindPoliceCarSpeedForWantedLevel (41c8a0-41caa0) match from Android's source; FindPoliceBoatMissionForWantedLevel
  (41ca50) is dual (only the crack's long `push 0`). SalihOPP's 2026-11-08 claim on them had had no activity since.
  Two PC forms: `MAX(CruiseSpeed, 6)` (Android has `MAX(6, ...)`), and FindPoliceCarMission's levels written as
  `(rand & 3) < N ? BLOCK : RAM` with WANTED_CLEAN/WANTED_LEVEL1 as a case of their own (symptoms 1432).
- Collision.cpp's four static-matrix destructors (855ff0-856020): their keys were already in Collision.cpp's aliases.
- Vehicle.cpp's inline copies 6d09c0-6d0af0: `~CAEVehicleAudioEntity` (with its unwind funclet 8486b0),
  `CTimeCycle::GetSunCoreRed/Green/Blue`, `CVehicleModelInfo::GetRemapTxdIndex` (returning `int`: the copy sign-extends,
  and GetRemapIndex/SetRemap still match), `GetComponentsUsed`, `CTrailer::NoSupportRequired`, and
  `CEntity::SetTypeVehicle` (declared in Entity.h, defined `inline` in Vehicle.cpp as #2075 does, and the constructor
  calls it as Android does).
- carctrl.cpp's `CCarPathLink::GetCoors` copy (420a60) and font.cpp's CFontDetails/CFontRenderState constructor and
  destructor copies (7185c0-7185f0, in font.obj's order, right before AsciiToGxtChar).
- `CPedIntelligence::GetPedDecisionMakerTypeInGroup` (5feca0): Android declares it; defined `inline` in
  PedIntelligence.cpp, and MakeDecision reads the member through it (Android reads it directly there, but the copy sits
  in PedIntelligence.cpp's run, so PC's file called it).
- `CTimeCycle::SetFogRed/Green/Blue` (53d550-53d570), Main.cpp's copies: declared in TimeCycle.h, defined `inline` in
  Main.cpp, and the lightning-flash arm calls them as Android does.
- `CVector::FromCross` (70f890) as Android's member, defined `inline` in StencilShadows.cpp in place of the file-local
  helper (the two drafts that use it are unchanged, 1705 and 1780 bytes off).

**Pads and the reserve.** Every declaration was checked with a full build against the right original exe.
- SetTypeVehicle and GetPedDecisionMakerTypeInGroup flipped only PedGroup (one count works).
- FromCross's declaration took PlayLoadedDialogue (4e6f60) into a window that needs no pad, so #853's five names in
  AEPoliceScannerAudioEntity.cpp are gone (nsweep at line 1 then: PlayLoadedDialogue 3 up / 14 down,
  FinishedPlayingScannerDialogue 34 / 14).
- The three SetFog declarations cost about 6 symbols (2 each, going by where the sweeps' windows sit) and flipped
  Process_DW_HeliChaseCam (51a740) and LoadHandlingData (5bd830). A sweep at the declarations' line in TimeCycle.h gave
  the windows 518500 {0-20, 22, 27, 35-64}, 51b120 {0-5, 27-64}, 51a740 {6-13, 40-42, 47-59}, 5bd830 {5-60, 62}; their
  common part is 47-59, so four reserve getters went (CAnimBlendAssociation::IsUnknown40/80/400/2000, only
  AnimBlendUpdate.cpp used them, now Android's `IsFlagSet(ASSOC_HAS_TRANSLATION / ASSOC_HAS_X_TRANSLATION /
  ASSOC_PARTIAL_NO_BLEND_WEIGHT / ASSOC_IGNORE_TRANSLATION)`), putting all four at 52. One getter (IsUnknown400 alone)
  left 51a740 and 5bd830 broken, as the windows predict. The reserve is four getters smaller: in AnimBlendAssociation.h only
  IsRunning, IsRepeating, IsPartial, IsMovement and IsFacial (both classes) are left, plus WeaponInfo.h's four.
- Re-tuned by sweeping: PedGroup's pad 29 -> 37 (it only ever matches at one count), Stats' D0-D3 -> D0-D7 (the middle of
  6-9).

**Learned.**
- `build/gta_sa_original.exe` is overwritten by a build that doesn't match, and try-func and nsweep compare against it,
  so after a flip both report false matches. Copy a matching `gta_sa_original.exe` from another checkout (the compact exe
  is the same for every matching build) before sweeping.
- Scanning `build/src/*.obj` for byte-identical unaccepted functions near each unplaced address found 13 placeable
  copies (symptom 1432-compiled-objects-...). Helper: /home/owner/.cache/gtasa-pc/helpers/left2/copyscan.py.

**Refused.** Camera.cpp's copies filed under BugstarPC.cpp and Pad.cpp all match with config rows only (no Camera.cpp
edit): 5096f0 `tanf`, 509700 `CDraw::SetNearClipZ`, 509710 `SetFarClipZ`, 509740 `CMaths::Tan`, 509750 `CMaths::ASin`,
5098c0 `CWeapon::GetWeaponState`, 509970 `CTaskSimpleGangDriveBy::SetUpForCameraFire`. The permission system refused
accepting them into Camera.cpp, so they're left for the maintainer (`try-func.py src/Game/Core/Camera.cpp <addr>
--symbol <name> --accept`; tanf/Tan are byte-identical, the order above follows Camera.obj's symbol order).

**Left, with what's known:**
- 5e9f10: PedAttractor.obj's only unplaced `_Ptr_cat` is `_Ptr_cat<_Ptrit<CVector>, _Ptrit<CVector>>`, but the slot sits
  where the `const CTask **` overload would go (#2089 moved that name to Game.cpp's 53c4e0). Not decided.
- 6d0a80: `(int)nBodyDirtLevel & 15` as a function; Android's GetBodyDirtLevelUInt8 has no `& 15`, so no name.
- 509a10/509a20: two bare `ret`s, one of which is Camera.cpp's `~CIdleCam`.
- The header-constant initialisers (84d330, 84e110, 84f9a0-84fa40, 850dd0-850e70) still have no single owning file.
