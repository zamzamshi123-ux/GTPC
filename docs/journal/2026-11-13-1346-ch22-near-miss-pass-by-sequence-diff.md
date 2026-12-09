# 2026-11-13: ch22, the near misses ranked by a sequence diff; MakeTyresMuddySectorList and WinMain match

**Done.** Carried on ch21's pass (2026-11-13-1316). Measured the 157 game drafts again from 25e35dd84, this time also
by a sequence diff of the two instruction streams (cam4's `sd.py`: jump and call targets and absolute addresses
normalised, here also scaled-index displacements, with what follows the last `ret` dropped so that jump tables don't
count). "Instr." is the larger of the two sides' differing instructions; R = in config/rewritten.csv:

| Instr. | Bytes | Address | Function | |
|---|---|---|---|---|
| 1 | 1 | 66ebe0 | `CTaskComplexFollowNodeRoute::CalcGoToTaskType` | zsrv's mtx |
| 1 | 2 | 5fc4a0 | `CPedGroupIntelligence::Process` | R |
| 1 | 5 | 748710 | `WinMain` | **matches here** |
| 1 | 6 | 501960 | `CAEVehicleAudioEntity::ProcessDummyJet` | audio |
| 1 | 25 | 6cf1a0 | `CTrailer::SetupSuspensionLines` | #281 |
| 2 | 2 | 5ea220 | `CPedAttractorManager::IsApproachable` | zsrv's mtx |
| 2 | 393 | 627600 | `CTaskSimpleGangDriveBy::LookForTarget` | ch19 |
| 2 | 5 | 45d060 | `sub_45d060` (replay.cpp) | read, not changed (below) |
| 2 | 31 | 62e540 | `CTaskSimpleStealthKill::ProcessPed` | |
| 2 | 14 | 501650 | `CAEVehicleAudioEntity::ProcessPlayerJet` | audio |
| 3 | 20 | 73af00 | `FireOneInstantHitRound` | R |
| 4 | 129 | 5ef710 | `CPedAttractorManager::RestoreStuffFromMem` | |
| 5 | 34 | 5618d0 | `CTimer::UpdateVariables` | ch21 |
| 5 | 35 | 4e2ee0 | `CAEPedAudioEntity::Service` | audio |
| 6 | 4 | 512b10 | `CCam::Process_AttachedCam` | Camera.cpp |
| 6 | 38 | 5d8cd0 | `pluginEnvMatStreamWriteCB` | |
| 7 | 1 | 4cc5c0 | `sub_4cc5c0` (d3d9raster.c) | |
| 7 | 54 | 70e1c0 | `CSprite::Set4Vertices2D` | Sprite.cpp |
| 8 | 16 | 6feda0 | `CCustomRoadsignMgr::CreateRoadsignAtomicA` | zsrv's fin, 13:05 |
| 8 | 1 | 6098f0 | `CPlayerPed::ProcessAnimGroups` | ch21 |
| 9 | 23 | 5d8980 | `IsEnvirinmentMappingSupprted` | |
| 9 | 13 | 6997e0 | `CCover::Update` | zsrv's mtx |
| 9 | 29 | 5dd100 | `copyAtomicGeometry` | |
| 9 | 32 | 5d9780 | `pluginEnvAtmCopyConstructorCB` | ch20, 13:08 |
| 9 | 8 | 6ae0d0 | `CPed::MakeTyresMuddySectorList` | **matches here** |
| 9 | 43 | 58c250 | `CHud::DrawSubtitles` | |
| 12 | 1653 | 4a2c40 | `FxEmitterBP_c::Render` | |
| 13 | 8 | 588050 | `CRadar::DrawBlips` | ch21 |
| 14 | 60 | 685170 | `CTaskComplexWalkAlongsidePed::ControlSubTask` | |
| 15 | 36 | 563950 | `CWorld::TestForBuildingsOnTopOfEachOther` | ch21 |
| 15 | 221 | 5f8900 | `CGroupEventHandler::ComputeResponseLeaderEnteredCar` | |
| 16 | 730 | 73aac0 | `CWeapon::FireSniper` | |
| 18 | 2143 | 575130 | `CMenuManager::PrintMap` | |
| 19 | 222 | 745920 | `Resolutions` | |
| 19 | 147 | 554fe0 | `CRenderer::ScanWorld` | |

A one-byte draft can be several instructions here (4cc5c0: a jump's target moves, and the normalised streams then
differ in what follows), and a draft thousands of bytes off can be a dozen.

Two matched:

- `CPed::MakeTyresMuddySectorList` (6ae0d0, 8 bytes): `pNode` initialised at its declaration, ahead of pCar and
  pBike's NULLs, with a `while` for Android's `for (pNode = list.GetHeadPtr(); pNode;)`, turned the bike loop's two
  reloads round; `pVehicle->m_baseVehicleType` for one of the two `GetBaseVehicleType()` calls gave the symbol count
  ch18 had worked out for the products (FAKEMATCH #2251).
- `WinMain` (748710, 5 bytes): the title movies' skip test written once under `case 2:` and once under `case 4:`
  (FAKEMATCH #2252). Its `nullsub_58()` is `CMemoryMgr::Shutdown()`, matched since: the call and the declaration are
  changed, as the compare said the reference went there.

**Learned.**

- The order of two reloads at a latch follows the live ranges' ids, and what the function does ahead of a variable's
  first assignment moves an id without moving a priority (docs/symptoms/2026-11-13-1338-two-reloads-*). The lever
  that found it: leave the variable uninitialised, and see whether the difference flips.
- `call; mov ecx, eax; add esp, n` for the usual `call; add esp, n; mov ecx, eax` is the block's own order, and the
  block has it where two copies of the call were merged (docs/symptoms/2026-11-13-1344-a-this-copy-*). Found by
  scanning the built exe for the byte pattern and reading the source of the matched functions that have it. No other
  game draft has that sign.
- `sub_45d060` (2 instructions): there's no Android text (replay.cpp isn't in it), and the notes of five passes cover
  the scheduler's side; nothing was compiled.

**Decided.** The `while` and the initialised `pNode` aren't tagged: the bytes decide the order of the head's read and
the NULLs, and neither form is bent. The member read in one test of two is tagged, as it's a count.

**Next.** `CBulletTraces::AddTrace`, `sub_4cc5c0`, then the free rows of the table from the top: 62e540, 5ef710,
5d8cd0, 5d8980, 5dd100, 58c250.
