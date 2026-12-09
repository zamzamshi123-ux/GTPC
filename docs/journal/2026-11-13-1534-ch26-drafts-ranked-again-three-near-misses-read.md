# 2026-11-13: ch26, the game drafts ranked again; three near misses read against the logs, none matched

**Done.** Carried on ch22's and ch24's pass (2026-11-13-1346, -1452) from 0f11e1e43. Ranked the 142 game drafts
again by a sequence diff of the two instruction streams (ch24's `rank2.py` and `rerank.py`, what follows the last
`ret` dropped). "Instr." is the larger of the two sides' differing instructions; R = in config/rewritten.csv; the 78
rows up to 47 instructions:

| Instr. | Bytes | Address | Function | File | |
|---|---|---|---|---|---|
| 1 | 1 | 66ebe0 | `CTaskComplexFollowNodeRoute::CalcGoToTaskType` | TaskGoTo.cpp | zsrv's s24: matched, in a PR to come |
| 1 | 6 | 501960 | `CAEVehicleAudioEntity::ProcessDummyJet` | AEVehicleAudioEntity.cpp | audio |
| 1 | 25 | 6cf1a0 | `CTrailer::SetupSuspensionLines` | Trailer.cpp | ch21, released |
| 2 | 2 | 5ea220 | `CPedAttractorManager::IsApproachable` | PedAttractor.cpp | zsrv's mtx, released 13:23 |
| 2 | 393 | 627600 | `CTaskSimpleGangDriveBy::LookForTarget` | TaskAttack.cpp | read, nothing compiled (below) |
| 2 | 5 | 45d060 | `sub_45d060` | replay.cpp | below |
| 2 | 31 | 62e540 | `CTaskSimpleStealthKill::ProcessPed` | TaskAttack.cpp | below |
| 2 | 14 | 501650 | `CAEVehicleAudioEntity::ProcessPlayerJet` | AEVehicleAudioEntity.cpp | audio |
| 3 | 20 | 73af00 | `FireOneInstantHitRound` | Weapon.cpp | R |
| 4 | 129 | 5ef710 | `CPedAttractorManager::RestoreStuffFromMem` | PedAttractor.cpp |  |
| 5 | 60 | 486720 | `CTheScripts::ReadObjectNamesFromScript` | script5.cpp | R, zyqvolt |
| 5 | 5 | 4f0000 | `CAESoundManager::Service` | AESoundManager.cpp | audio |
| 5 | 134 | 470750 | `CStreamedScripts::ReadStreamedScriptData` | script11.cpp | R, zyqvolt |
| 5 | 34 | 5618d0 | `CTimer::UpdateVariables` | Timer.cpp | below |
| 5 | 35 | 4e2ee0 | `CAEPedAudioEntity::Service` | AEPedAudioEntity.cpp | audio |
| 6 | 4 | 512b10 | `CCam::Process_AttachedCam` | Camera.cpp | cam6 |
| 6 | 4 | 4e50e0 | `CAEPedSpeechAudioEntity::RequestPedConversation` | AEPedSpeechAudioEntity.cpp | audio |
| 6 | 38 | 5d8cd0 | `CCustomCarEnvMapPipeline::pluginEnvMatStreamWriteCB` | CustomCarEnvMapPipeline.cpp |  |
| 6 | 26 | 4fee20 | `CAEVehicleAudioEntity::ProcessAIHeli` | AEVehicleAudioEntity.cpp | audio |
| 6 | 18 | 4e13a0 | `CAEPedAudioEntity::HandleFootstepEvent` | AEPedAudioEntity.cpp | R, audio |
| 7 | 34 | 612f90 | `CPopulation::ChooseCivilianOccupation` | Population.cpp | R |
| 7 | 54 | 70e1c0 | `CSprite::Set4Vertices2D` | Sprite.cpp | zyqvolt |
| 8 | 48 | 470510 | `CScriptResourceManager::RemoveFromResourceManager` | script11.cpp | R, zyqvolt |
| 8 | 16 | 6feda0 | `CCustomRoadsignMgr::CreateRoadsignAtomicA` | CustomRoadsignMgr.cpp |  |
| 8 | 1 | 6098f0 | `CPlayerPed::ProcessAnimGroups` | PlayerPed.cpp | ch21, released |
| 8 | 147 | 5105c0 | `CCam::Process_M16_1stPerson` | Camera.cpp | cam6 |
| 9 | 23 | 5d8980 | `IsEnvirinmentMappingSupprted` | clouds.cpp |  |
| 9 | 13 | 6997e0 | `CCover::Update` | cover.cpp |  |
| 9 | 50 | 6af420 | `CAutomobile::PlaceOnRoadProperly` | Automobile.cpp | R, zsrv |
| 9 | 32 | 5d9780 | `CCustomCarEnvMapPipeline::pluginEnvAtmCopyConstructorCB` | CustomCarEnvMapPipeline.cpp |  |
| 9 | 1377 | 6b9250 | `CBike::ProcessControl` | Bike.cpp | zsrv |
| 10 | 752 | 4cc970 | `rxD3D9VideoMemoryRasterListRestore` | d3d9raster.c | R |
| 11 | 58 | 557530 | `CRope::Update` | Ropes.cpp | R |
| 13 | 8 | 588050 | `CRadar::DrawBlips` | Radar.cpp |  |
| 14 | 60 | 685170 | `CTaskComplexWalkAlongsidePed::ControlSubTask` | TaskPartner.cpp | zsrv's s24 |
| 14 | 326 | 710d50 | `sub_710d50` | StencilShadows.cpp | zyqvolt |
| 15 | 36 | 563950 | `CWorld::TestForBuildingsOnTopOfEachOther` | World.cpp | ch25 |
| 15 | 42 | 4dfe30 | `CAEBankLoader::readAudioStreams` | AEBankLoader.cpp | audio |
| 15 | 1066 | 6c94a0 | `CPlane::PreRender` | Planes.cpp | R |
| 15 | 221 | 5f8900 | `CGroupEventHandler::ComputeResponseLeaderEnteredCar` | PedGroup.cpp |  |
| 16 | 58 | 4e7990 | `GetMovieMedia` | AudioFileQT.cpp | audio |
| 16 | 16 | 5f5a30 | `CPedGeometryAnalyser::GetIsLineOfSightClear` | PedGeometryAnalyser.cpp | R |
| 17 | 2927 | 6f86a0 | `CTrain::ProcessControl` | train.cpp | ch25 |
| 18 | 2143 | 575130 | `CMenuManager::PrintMap` | Frontend.cpp |  |
| 18 | 342 | 4e3a00 | `CAEPedSpeechAudioEntity::SetUpConversation` | AEPedSpeechAudioEntity.cpp | audio |
| 18 | 4 | 5245b0 | `CCam::Process_FollowCar_SA` | Camera.cpp | R, cam6 |
| 18 | 148 | 70e2d0 | `CSprite::Set4Vertices2D` | Sprite.cpp | zyqvolt |
| 19 | 222 | 745920 | `Resolutions` | osw.cpp |  |
| 19 | 147 | 554fe0 | `CRenderer::ScanWorld` | Renderer.cpp |  |
| 19 | 691 | 4e6550 | `CAEPedSpeechAudioEntity::AddSayEvent` | AEPedSpeechAudioEntity.cpp | audio |
| 20 | 34 | 5d9600 | `CCustomCarEnvMapPipeline::pluginEnvMatCopyConstructorCB` | CustomCarEnvMapPipeline.cpp |  |
| 20 | 118 | 470980 | `CTheScripts::AddToListOfConnectedLodObjects` | script11.cpp | R, zyqvolt |
| 21 | 200 | 5d13e0 | `CGenericGameStorage::GenericSave` | GenericGameStorage_overlap.cpp | R |
| 21 | 1507 | 47d210 | `CRunningScript::ProcessCommands400To499` | script2.cpp | zyqvolt |
| 23 | 578 | 4caae0 | `rwD3D9RasterCopyQuad` | d3d9raster.c |  |
| 24 | 75 | 6a8c00 | `CAutomobile::ProcessBuoyancy` | Automobile.cpp | R, zsrv |
| 25 | 67 | 6e7d40 | `CWaterLevel::AddWaterLevelTriangle` | WaterLevel.cpp | zyqvolt |
| 25 | 150 | 747eb0 | `MainWndProc` | osw.cpp |  |
| 25 | 191 | 71e5d0 | `COccluder::ProcessOneOccluder` | occlusion.cpp |  |
| 27 | 36 | 723750 | `CBulletTraces::AddTrace` | specialfx.cpp |  |
| 27 | 1226 | 48a320 | `CRunningScript::ProcessCommands1100To1199` | script6.cpp | R, zyqvolt |
| 30 | 782 | 4165b0 | `CCollision::TestSphereTriangle` | Collision.cpp | R, zsrv |
| 31 | 132 | 672080 | `CTaskComplexAvoidOtherPedWhileWandering::ComputeAvoidSphere` | TaskGoTo.cpp |  |
| 34 | 271 | 455000 | `CPickups::RenderPickUpText` | pickups.cpp |  |
| 37 | 193 | 4e0450 | `CAEBankLoader::UpdateVirtualChannels` | AEBankLoader.cpp | audio |
| 37 | 178 | 6750a0 | `CTaskInteriorBeInHouse::GetInfoForPedToUse` | TaskInterior.cpp |  |
| 37 | 296 | 4619c0 | `CRoadBlocks::CreateRoadBlockBetween2Points` | roadblocks.cpp | R |
| 38 | 305 | 5e0820 | `CPed::PositionPedOutOfCollision` | Ped.cpp |  |
| 40 | 230 | 642ae0 | `CTaskSimpleCarDrive::ProcessArmBopping` | TaskCar.cpp |  |
| 44 | 359 | 66bd40 | `CTaskComplexGotoDoorAndOpen::CreateFirstSubTask` | TaskGoTo.cpp |  |
| 44 | 120 | 606ba0 | `CPedAcquaintanceScanner::AddAcquaintanceEvent` | PedIntelligence.cpp |  |
| 44 | 766 | 71a220 | `CFont::ProcessCurrentString` | font.cpp |  |
| 44 | 316 | 720640 | `CSkidmarks::Render` | skidmarks.cpp |  |
| 46 | 550 | 45c4b0 | `CPlayerPedData::operator=` | replay.cpp | R |
| 47 | 1387 | 469390 | `CRunningScript::ProcessCommands200To299` | script.cpp | R, zyqvolt |
| 47 | 68 | 63e990 | `CTaskComplexEnterCar::CreateNextSubTask` | TaskCar.cpp | R |
| 47 | 129 | 60dc50 | `CPlayerPed::FindWeaponLockOnTarget` | PlayerPed.cpp | ch25 |
| 47 | 15 | 587000 | `CRadar::DrawEntityBlip` | Radar.cpp | R |

There were 157 drafts when ch22 ranked them. `CAESoundManager::Service` (4f0000) is new near the top since tri3's
work on it; the other rows under 10 instructions were in ch22's table.

- `sub_45d060` (45d060, 5 bytes): unchanged in code. What decides its two loads is now measured: the first region's
  edge is the original's already, and the order follows the second region's length, i.e. where the block ended when
  it was scheduled (docs/symptoms/2026-11-13-1533-two-loads-*). About 30 forms compiled; a real `if` after the `pos` copy
  gives the original's order with the test left in the code, and nothing found ends the block there without a trace.
- `CTimer::UpdateVariables` (5618d0, 34 bytes): unchanged. Sixteen more forms in its comment: an integer limit, the
  clamp written out twice and SetTimeStep through a `const float &` all still thread; a `(double)` cast in the test
  alone stops it and keeps MIN's 3.0f a dword (22-23 bytes), but the test's constant is then a qword and the result
  stays on the x87 stack.
- `CTaskSimpleStealthKill::ProcessPed` (62e540, 31 bytes): unchanged. The separate-ifs form is a single hunk by
  sequence diff (where the merged `mov al, 1` sits); its log shows the exit as two labels with the `pop edi` stub
  between the last `return false` and the function's own. Three more end shapes, all the separate-ifs layout.
- `CTaskSimpleGangDriveBy::LookForTarget` (627600): read against ch19's rule, nothing compiled, not claimed. The
  draft's log merges the four fixed cases in the order FWD, BAK, LHS, RHS (`merge tail n=1 ... swapped=0`), into the
  `nChooseSide == 0` arm, the `nChooseFB == 1` arm, the `nChooseSide == 1` arm and the `nChooseLR == 1` arm. The
  original's three merged ones are in those same arms; RHS is the only one whose side arm can't take it, as `== 3`
  assigns the variable (`mov al, dl`).
- Not reached: `ScanWorld`, 5f8900, 5ef710, 5d8cd0, 723750, 6098f0.

**Learned.**

- A scheduler tie can be a block's length: a global's load counts every later may-alias store of its region as a
  successor, a frame local's load none, so which of the two issues first depends on how many such stores follow in
  the region. `try-func`'s 5 bytes in 45d060 are that and not a node count.
- In the logging compiler's output every `merge`, `pull` and `copy` line of a function comes before its `sched`
  lines: cross-jumping and the layout pass run before the scheduler, so an `if` with equal arms (ch24's FireSniper
  form) is one block again by the time it's scheduled and can't be used to end a region.
- An epilogue copied in place of a jump is scheduled with the block it's copied into (the `_epop` nodes share a
  region with the `mov al, 1` before them in `CReplay::IsThisPedUsedInRecording`'s log).

**Decided.** No FAKEMATCH form was taken for 45d060: every form that gives the order leaves a test in the code.

**Next.** For 45d060, what makes cl 13 end a block and emit nothing for it after scheduling (the three replay
functions with this copy are all drafts; `CCamera::CopyCameraMatrixToRWCam`, with the same twelve stores from
`this`, matches). For 62e540, when C2 puts the restore stub somewhere other than just before the exit label. Then
`ScanWorld` and the rest of ch24's list.
