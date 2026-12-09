# 2026-11-13: the dropped-declarations sweep again, and MakeTyresMuddySectorList 1016 bytes off to 8 (ch18)

**Done.**

- **The sweep** (helpers/ch18/ddiff.py, auto.py, table.py). Every `nonmatching` row under config/matched/Game, 168
  drafts, had its local declarations (names, types, order, initialisers, block depth) compared with Android's function
  of the same name. 24 couldn't be compared (no Android function of that name: Audio loaders, replay.cpp, the d3d9 files, osw.cpp
  and unnamed ones; or a symbol the script doesn't parse), 45 declare the same names, types, order, initialisers and depths, and 99 differ. Of those 99, 37 are in
  files that weren't mine to edit (Audio, WaterLevel.cpp, Sprite.cpp, StencilShadows.cpp, script*.cpp, Camera.cpp,
  d3d9raster.c, CustomCarEnvMapPipeline.cpp, osw.cpp, TaskAttack.cpp) and 18 had a claim under six hours old, which
  left the 44 in the table. For each, auto.py compiled Android's set into the draft and measured it with
  `try-func.py ... --flags /DNONMATCHING`: every Android-only declaration at once (at Android's place among the
  draft's, and all at the function's top; with Android's initialisers, and with only the literal ones), each one by
  itself where there were six or fewer, Android's type for each local whose type differs, and Android's initialiser
  (or none) for each whose initialiser differs. A second pass left out what the PC file can't compile (the touch
  widgets, mobile settings). 283 variants over 66 drafts (the 44 and 22 with the same declarations, measured once as a
  baseline), 105 of which didn't compile. **None matches**, and three are nearer by aligned lines; none of the three
  is kept:
  - `CRope::Update` (557530) 58 to 54 bytes with Android's `bool bCheckController = true;` at the function's top. It's
    Android's touch-widget flag, PC's code has no use for it, and at Android's own place it changes nothing, so it's a
    count pad.
  - `CInformGroupEventQueue::Add` (4b7cd0) 257 to 243 without the draft's `= 0` on `i`. Events.cpp is zyqvolt's:
    reported on #36, not edited.
  - `CVehicle::FlyingControl` (6d85f0) 5965 to 5907 with `fSpeedDampingScale` declared without its 1.0f, but the
    draft has no else arm that sets it (ch11 read that off the asm), so one path would read it unset: not the same
    function.
- **By hand**, where the generator can't follow (a local moved to another block, merged with its first assignment, or
  a draft-only local): read for `CPed::PositionPedOutOfCollision` (5e0820: the draft declares bUsesCollision first on
  purpose, for the stack slot), `CTaskComplexFollowPedFootsteps::ControlSubTask` (695090: `i` at the top on purpose,
  for ebx), `CTrailer::SetupSuspensionLines` (6cf1a0: `i2` is only the second loop's name), `cTransmission::
  CalculateDriveAcceleration` (6d05e0: the statics' order is the data's), `CAtomicModelInfo::
  SetupVehicleUpgradeFlags` (4c4570: Android's `static const` tables take 472 bytes to 215 but 62 aligned lines to 72,
  as the original builds both tables on the stack) and `CAutomobile::ProcessBuoyancy` (6a8c00: Android's `uint8` for
  Red, Green and Blue compiles to the same 75 bytes as the draft's mix of float and uint8, so the mix isn't needed).
  `DoVehicleLights` and `DoHeadLightEffect` declare what Android does.
- **`CPed::MakeTyresMuddySectorList`** (6ae0d0, Automobile.cpp, #273), from ch17's count of constant reads, not from
  its declarations (they are Android's): 1016 bytes off to 8, still a draft. The wheel ratio tests compare with a
  literal 1.0f (746), the two MINs take the constant first (14), and the bike arm clears pCar first (8). What's left
  is in its comment: the DistSqr x products' operand order, which one symbol fewer gives (4 bytes), and two reloads at
  the bike loop's latch.
- **Tried and not kept** (Job 2): `CTrain::ProcessControl` (6f86a0): DerailSpeed and BendyLimit as function statics
  (at the top, first, or in the player block) compile to the same bytes as the file statics; `NextNode = CurrentNode;
  NextNode++;`, `+= 1` and a `(UInt16)` cast at the rear loop's entry give the same bytes too, and with the index
  through NextNode it's worse (2946). `CVehicle::DoVehicleLights` (6e1a60): the second DoHeadLightEffect calls'
  last argument as `false`, `!bUseFR`, `!m_bLightOnFR`, `bForcedOff`, or the `||` turned round, 1595 to 2060 bytes
  against 1585. `CRadar::DrawEntityBlip` (587000): read with the scheduler's log, below.

**Learned.**

- docs/symptoms/2026-11-13-1224-a-static-const-where-the-original-reads-the-shared-literal-...: a header's
  `static const float` compared where the original reads the pooled literal is a difference in the function's
  symbols, not only in one operand, and two such differences can each look worse alone.
- The sweep's result is the same as zsrv's (#2112): putting Android's declarations back mechanically matches nothing by
  itself. Today's matches that came from declarations each needed the PC statement that uses the local. What the
  remaining Android-only locals are: mobile-only code (the radar and enter-car widgets, MobileSettings, touch
  flags), a different algorithm (`TestSphereTriangle`), or locals whose value the PC code takes another way.
- An unused scalar with a literal initialiser changed nothing, at Android's place or at the top (`all` and `alltop`
  give the base's bytes): `probAtSink = 0` in 6750a0, the four `= false` blend flags in 6513a0, `bOnHardDrive` and
  `bCopyToHardDrive` in 40cba0, `koBaseAnim` in 73af00. CRope::Update's `bCheckController = true` at the top is the
  one that moved anything.
- MakeTyresMuddySectorList's x products: `(WheelOffsetXFormed.x - GetPosition().x)` twice gives two front-end
  temporaries for the position pointers, numbered in a row, and the product's operands are sorted by the pointer's
  number modulo 4 (the `commute` line: `[$T$685+0]` at `104.42fe` ahead of `[$T$684+0]` at `104.02fe`). The original's
  order in both terms (first pointer, second; fourth, third) fixes the first pointer's number at 3 modulo 4, so the
  log gives the count wanted (one fewer, or three more) without a sweep.
- `CRadar::DrawEntityBlip`'s 15 bytes, in the scheduler's log: the runway's angle is `fld direction` (node 15),
  `fmul PI/180` (node 16, priority 323584, ready one cycle after the load), then `movsx eax, bp` (node 17, 280576).
  Ours issues 16 ahead of 17, as its priority says; the original has `fld / movsx / mov / fmul`. A guess, not
  measured: its multiply became ready two cycles later, which is the latency the log gives an x87 result (3) against
  a load's 1, so what the original multiplies by PI/180 may not be the loaded member itself. No form was tried.
- The train's rear entry: the scheduler's log has cl's `xor edx, edx` as a node of its own ahead of `mov dx,
  [CurrentNode]`, with a latency of 7 from the load to `inc edx`, and no `xor` where the 16-bit value is only read
  through `movzx` (the SegmentLength block). So the `xor` is there for a later read of the whole register, and the
  original's entry has that read (`inc edx`) and no `xor`.

**Decided.** The draft keeps Android's three locals (pEntity, pVehicle, DistSqr): leaving one out is 4 bytes nearer,
but it would be a declaration dropped for a count, with nothing in the asm to say which. `bCheckController` isn't
added to CRope::Update for the same reason.

**Next.** MakeTyresMuddySectorList: what in the original numbers one symbol fewer ahead of the car loop's DistSqr
(an inline getter written as a member read is one fewer, 2026-11-13-0807: either GetBaseVehicleType() as
`pVehicle->m_baseVehicleType` gives the 4 bytes, GetCurrentScanCode() as the static doesn't), and what gives the bike loop's `this` a
higher priority than pBike at the latch. For a later sweep: compare the drafts' *statements* that read each
Android-only local, as the declarations alone are now measured.

**The table.** Bytes differing / aligned lines in hunks (stack offsets masked), before; then what differs, and what
the variants did (`all`: every Android-only declaration at Android's place; `alltop`: at the top; `m:`: one; `i:`: an
initialiser; `t:`: a type).

| Address | Function | Before | Differences from Android | Variants |
|---|---|---|---|---|
| 40c6b0 | `CStreaming::ConvertBufferToObject` | 885/99 | Android only: pHasLoaded, fail; draft only: txd, parent | 7 tried, 7 compiled; no change |
| 40cba0 | `CStreaming::RequestModelStream` | 439/66 | Android only: pToLoad, txdIndex, bOnHardDrive, bCopyToHardDrive; draft only: txd; scope: pModelInfo, animIndex | 6 tried, 6 compiled; no change |
| 4165b0 | `CCollision::TestSphereTriangle` | 782/45 | Android only: A, B, C, AB, rr (+23); draft only: normal, fDistanceToPlane, vec1, vec2, vec3 (+20) | 40 tried, 10 compiled; 1 change it, none for the better |
| 416ba0 | `CCollision::ProcessSphereTriangle` | 1183/120 | initialiser: vec | 1 tried, 1 compiled; no change |
| 41da30 | `CCarAI::UpdateCarAI` | 139/173 | initialiser: StuckDur, DesiredMultiplier; order: bOnLand | 1 tried, 1 compiled; 1 change it, none for the better |
| 455000 | `CPickups::RenderPickUpText` | 271/42 | draft only: WeaponType; type: StringToPrint | 1 tried, 0 compiled; no change |
| 4619c0 | `CRoadBlocks::CreateRoadBlockBetween2Points` | 296/30 | initialiser: bPlaceOnSide | 1 tried, 1 compiled; 1 change it, none for the better |
| 4a2c40 | `FxEmitterBP_c::Render` | 1653/12 | Android only: camDistSq, camArea, multAlpha; draft only: vecPos; initialiser: pNewRaster | 12 tried, 3 compiled; 2 change it, none for the better |
| 4b7cd0 | `CInformGroupEventQueue::Add` | 257/56 | Android only: iEmptySlot, timeToWait, pEventAcq; draft only: iFreeSlot, iTime, pAcquaintanceEvent; initialiser: i | 9 tried, 9 compiled; `i:i#0` 243/56 |
| 4c4570 | `CAtomicModelInfo::SetupVehicleUpgradeFlags` | 472/62 | type: pUpgradePrefixes, pReplacementPrefixes | 3 tried, 3 compiled; 3 change it, none for the better |
| 4c8e60 | `CVehicleModelInfo::PreprocessHierarchy` | 598/68 | Android only: pAtomic1, pAtomic2; draft only: vecPos | 15 tried, 11 compiled; 3 change it, none for the better |
| 4d47f0 | `CAnimManager::LoadAnimFile` | 1003/78 | type: pFilename | 1 tried, 1 compiled; no change |
| 52fe10 | `CControllerConfigManager::GetControllerSettingTextKeyBoard` | 522/156 | Android only: i; draft only: Key; type: ActionText, AsciiText, NewStringWithNumber | 6 tried, 3 compiled; no change |
| 557530 | `CRope::Update` | 58/16 | Android only: bCheckController; scope: Dist | 2 tried, 2 compiled; `alltop` 54/16 |
| 56f8d0 | `CPlayerInfo::Process` | 5971/26 | Android only: DropCoors, ResetTaxiTimer, CoopPassenger, pWidgetButtonEnterCar, vecVehicle (+4); type: Delta; initialiser: ReqChaseValue; scope: Delta, pCar, pBike, pTaskActive, pTask (+10); order: Delta | 23 tried, 15 compiled; 5 change it, none for the better |
| 575130 | `CMenuManager::PrintMap` | 2143/21 | draft only: status, MapTimeUpdater, PlayerCoors, PlayerPos, RadarPos (+17) | nothing to insert |
| 587000 | `CRadar::DrawEntityBlip` | 15/15 | Android only: BlipAlpha, pWidgetRadar, scale; initialiser: entity_dir; scope: entity_dir, vbh, bh, vec2Pheight, ph (+2) | 18 tried, 8 compiled; 6 change it, none for the better |
| 588050 | `CRadar::DrawBlips` | 24/100 | Android only: nWidgetAlpha, pWidgetRadar, isContact; draft only: top, bottom, left, right; initialiser: PlayerBlipColour | 12 tried, 4 compiled; 1 change it, none for the better |
| 5d13e0 | `CGenericGameStorage::GenericSave` | 200/65 | Android only: lastUseDataFence, amountToSave; type: diff; scope: diff, bCloseSuccess | 17 tried, 14 compiled; 1 change it, none for the better |
| 5e0820 | `CPed::PositionPedOutOfCollision` | 305/41 | initialiser: bUsesCollision; order: bUsesCollision | 1 tried, 1 compiled; no change |
| 5fc4a0 | `CPedGroupIntelligence::Process` | 2/0 | draft only: pHighest, pCurrent; initialiser: i | 1 tried, 1 compiled; 1 change it, none for the better |
| 6098f0 | `CPlayerPed::ProcessAnimGroups` | 1/1 | initialiser: nGroupChoice | 1 tried, 1 compiled; no change |
| 63e990 | `CTaskComplexEnterCar::CreateNextSubTask` | 68/94 | scope: pPedGroup, pEventLeaderExitedCarAsDriver, eventGroupEvent, event, nStatus | nothing to insert |
| 6513a0 | `CTaskUtilityLineUpPedWithCar::ProcessPed` | 3145/112 | Android only: fCurrTime, fTimeStep, bBlendUpToGround, bBlendUpFromGround, bBlendDownToSeat (+1); initialiser: fBlendDelta, fXBlend, fZBlend, fCurrentHeading; scope: fCurrentHeading; order: fCurrentHeading | 11 tried, 11 compiled; no change |
| 65c1e0 | `CTaskComplexSmartFleePoint::ControlSubTask` | 76/34 | initialiser: vDiff | 1 tried, 1 compiled; no change |
| 6669d0 | `CTaskComplexProstituteSolicit::ControlSubTask` | 902/81 | type: pString | 6 tried, 0 compiled; no change |
| 672080 | `CTaskComplexAvoidOtherPedWhileWandering::ComputeAvoidSphere` | 132/30 | type: nearbyPeds, accountedPeds | 3 tried, 3 compiled; no change |
| 6750a0 | `CTaskInteriorBeInHouse::GetInfoForPedToUse` | 178/39 | Android only: probAtSink; initialiser: probInBed, probInChair | 5 tried, 5 compiled; 1 change it, none for the better |
| 685170 | `CTaskComplexWalkAlongsidePed::ControlSubTask` | 60/19 | initialiser: vDiff | 1 tried, 1 compiled; no change |
| 6859a0 | `CTaskSimplePlayerOnFoot::ProcessPlayerWeapon` | 3000/115 | Android only: WeaponType, pTargetVehicle, bCarryingItem, pHitPed, pReloadAnim (+4); draft only: bTargeting, task, pPedGroup, groupEvent, bUseCrosshair; type: targetOnGround; initialiser: pStealthReadyAnim; scope: pTargetPed, pPlayerPedData, pFightTask, nCommand, offset; order: pTargetPed | 7 tried, 5 compiled; no change |
| 68dc60 | `CTaskComplexKillCriminal::CreateFirstSubTask` | 1405/25 | scope: event, pPartnersTask | nothing to insert |
| 695090 | `CTaskComplexFollowPedFootsteps::ControlSubTask` | 1087/71 | scope: i; order: i | nothing to insert |
| 6a8c00 | `CAutomobile::ProcessBuoyancy` | 75/7 | Android only: dummyColor, rgbaSplashWaterColor, vecOldMoveSpeed, rgbaSplashWaterColor2; type: Red, Green, Blue | 14 tried, 12 compiled; 6 change it, none for the better |
| 6af420 | `CAutomobile::PlaceOnRoadProperly` | 50/10 | Android only: pModelInfo | 4 tried, 4 compiled; no change |
| 6c7050 | `CHeli::ProcessControl` | 1661/49 | Android only: timer, TWEAK_HELI_FIRE_PAUSE; initialiser: bDoSearchLight, bFireSearchLightGun; scope: pSearchLightTarget | 10 tried, 10 compiled; 3 change it, none for the better |
| 6cf1a0 | `CTrailer::SetupSuspensionLines` | 25/2 | draft only: i2 | nothing to insert |
| 6d05e0 | `cTransmission::CalculateDriveAcceleration` | 495/12 | Android only: fBoost, MAX_SPEED_LIMIT_RANGE; draft only: pGear, fLimit; initialiser: fVal; order: fCheat | 3 tried, 3 compiled; no change |
| 6d85f0 | `CVehicle::FlyingControl` | 5965/132 | Android only: fCarGun; draft only: fLimit; initialiser: fTailPlane, fMaxMag, fRotorRotationSpeed, vecSpeedDampForce, fSpeedDampingScale | 10 tried, 8 compiled; `i:fSpeedDampingScale#0` 5907/129 |
| 6f86a0 | `CTrain::ProcessControl` | 2927/20 | Android only: DerailSpeed, BendyLimit | nothing to insert |
| 7086b0 | `CShadows::CastShadowEntityXY` | 229/22 | draft only: plane | nothing to insert |
| 70a960 | `CShadows::RenderStoredShadows` | 750/54 | Android only: useFullAlpha, tex, isAdditive, skipDraw, Brightness (+3); draft only: WaterZ, BigWaves, SmallWaves, MinX, MinY (+9); scope: MaxDeltaX, MaxDeltaY, XMin, XMax, YMin (+9) | 16 tried, 5 compiled; no change |
| 71a220 | `CFont::ProcessCurrentString` | 766/51 | Android only: isAscii, NewTilda, i; type: pNewStringChars, NewTempChars, LineCharStart, LastCharOfLine; initialiser: NumberSpaces, NumberLines | 11 tried, 6 compiled; 2 change it, none for the better |
| 720640 | `CSkidmarks::Render` | 316/54 | type: skidColor | 1 tried, 0 compiled; no change |
| 73af00 | `FireOneInstantHitRound` | 20/4 | Android only: koBaseAnim | 2 tried, 2 compiled; no change |
