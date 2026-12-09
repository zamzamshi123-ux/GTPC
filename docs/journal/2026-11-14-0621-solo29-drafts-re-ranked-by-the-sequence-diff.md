# solo29: every game draft re-ranked by the masked sequence diff

## What was done

Every game draft (96 rows of config/matched/Game marked nonmatching, RenderWare's d3d9raster.c ones included as they're
under Game/) compiled as try-func does (`try-func.py SRC ADDR --symbol S --diff --flags /DNONMATCHING`) on main at
00dd29336, and counted with the masked sequence diff (sd.py, `MASK=1 SCALED=1`: the larger of the two sides'
differing instructions over the whole listing). The same listings were counted the old way too (rank.py, which trims
each side after its last `ret`) to see where the two part.

Why the old ranking overstated some drafts: the listing ends at the original's size, so when ours is longer the
original side can lack its final `ret`. Trimming at the last `ret` then cuts the original back to an early return's
`ret` and counts everything after it as one hunk: 6d05e0's original side was cut at its first `ret 0x20` (line 125 of
293), 220 instead of 12. Underranked by it: 6d05e0 (old 220, now 12), 629920 (559, 14), 5f1fa0 (850, 71), 72cae0
(195, 27, done by solo25 in #2408), 68dc60 (80, 21), 6669d0 (81, 47), 436540 (49, 25), 6ed9a0 (23, 5), 4e7990 (16,
2), 5d8980 (8, 2). The other way, it understated drafts whose rest after a mid-function `ret` differs: 627600 (2, now
26), 588050 (9, 64), 48a320 (18, 114), 41da30 (36, 172), 5ef710 (4, 22), 557530 (2, 16), 6a8c00 (0, 7).

## The new ranking's top 30

| # | sd | address | function | file | R | solo19 # (count) |
|---|---|---|---|---|---|---|
| 1 | 0 | 5ea220 | `CPedAttractorManager::IsApproachable` | Peds/PedAttractor.cpp |  | 1 (0) |
| 2 | 1 | 6cf1a0 | `CTrailer::SetupSuspensionLines` | Vehicles/Trailer.cpp |  | 3 (1) |
| 3 | 2 | 5d8980 | `IsEnvirinmentMappingSupprted` | Renderer/clouds.cpp |  | 16 (8) |
| 4 | 2 | 4e7990 | `GetMovieMedia` | Audio/AudioFileQT.cpp |  | 32 (16) |
| 5 | 2 | 45d060 | `sub_45d060` | Control/replay.cpp |  | 5 (2) |
| 6 | 3 | 612f90 | `CPopulation::ChooseCivilianOccupation` | Peds/Population.cpp | R | 12 (6) |
| 7 | 5 | 6ed9a0 | `CWaterLevel::RenderBoatWakes` | Vehicles/WaterLevel.cpp |  | 42 (23) |
| 8 | 5 | 4e2ee0 | `CAEPedAudioEntity::Service` | Audio/AEPedAudioEntity.cpp |  | 9 (5) |
| 9 | 6 | 512b10 | `CCam::Process_AttachedCam` | Core/Camera.cpp |  | 11 (6) |
| 10 | 7 | 6a8c00 | `CAutomobile::ProcessBuoyancy` | Vehicles/Automobile.cpp | R | 2 (0) |
| 11 | 7 | 70e1c0 | `CSprite::Set4Vertices2D` | Renderer/Sprite.cpp |  | 15 (7) |
| 12 | 8 | 6af420 | `CAutomobile::PlaceOnRoadProperly` | Vehicles/Automobile.cpp | R | 17 (8) |
| 13 | 9 | 5618d0 | `CTimer::UpdateVariables` | Core/Timer.cpp |  | 8 (5) |
| 14 | 9 | 6997e0 | `CCover::Update` | Task/cover.cpp |  | 20 (9) |
| 15 | 10 | 5f5a30 | `CPedGeometryAnalyser::GetIsLineOfSightClear` | Peds/PedGeometryAnalyser.cpp | R | 25 (10) |
| 16 | 12 (now 7) | 6d05e0 | `cTransmission::CalculateDriveAcceleration` | Vehicles/Transmission.cpp |  | 90 (220) |
| 17 | 12 | 554fe0 | `CRenderer::ScanWorld` | Core/Renderer.cpp |  | 27 (12) |
| 18 | 13 | 45d760 | `CReplay::ProcessLookAroundCam` | Control/replay.cpp |  | 23 (10) |
| 19 | 14 | 51b850 | `CCam::Process_DW_BirdyCam` | Core/Camera.cpp |  | 10 (5) |
| 20 | 14 | 710d50 | `sub_710d50` | Renderer/StencilShadows.cpp |  | 28 (14) |
| 21 | 14 | 720640 | `CSkidmarks::Render` | Renderer/skidmarks.cpp |  | 13 (6) |
| 22 | 14 | 629920 | `CTaskSimpleFight::ProcessPed` | Task/TaskAttack.cpp |  | 97 (559) |
| 23 | 15 | 563950 | `CWorld::TestForBuildingsOnTopOfEachOther` | Core/World.cpp |  | 29 (15) |
| 24 | 15 | 5f8900 | `CGroupEventHandler::ComputeResponseLeaderEnteredCar` | Peds/PedGroup.cpp |  | 31 (15) |
| 25 | 15 | 4dfe30 | `CAEBankLoader::readAudioStreams` | Audio/AEBankLoader.cpp |  | 30 (15) |
| 26 | 16 | 557530 | `CRope::Update` | Core/Ropes.cpp | R | 6 (2) |
| 27 | 16 | 5105c0 | `CCam::Process_M16_1stPerson` | Core/Camera.cpp |  | 19 (8) |
| 28 | 17 | 575130 | `CMenuManager::PrintMap` | FrontEnd/Frontend.cpp |  | 21 (9) |
| 29 | 17 | 4cc970 | `__rxD3D9VideoMemoryRasterListRestore` | RwStuff/d3d9raster.c | R | 24 (10) |
| 30 | 17 | 4e6550 | `CAEPedSpeechAudioEntity::AddSayEvent` | Audio/AEPedSpeechAudioEntity.cpp |  | 33 (17) |

R: in config/rewritten.csv. Some counts include relocation-only lines the mask doesn't reach (629920's `[edi + 85h]`
against `[edi + 0c17155h]`, 68dc60's vtable store), so the real difference is smaller than the count there.

## The underranked drafts, closest first

- **6d05e0** `cTransmission::CalculateDriveAcceleration`, 12 to 7 (495 to 490 bytes). `float fMult = 1.0f, fScale;`
  with `fMult = 1.0f;` again at the end of the third gear branch gives the original's loads in all three branches (the
  first two from fMult's home, the third the constant); 16 combinations of initialiser and per-branch assignments
  (first or last) and four chain shapes measured. Only the home's store is left: one ahead of the test where the
  original has one in each of the first two branches. The second assignment isn't believed to be the original's, so
  it stays a draft (docs/symptoms/2026-11-14-0621).
- **629920** `CTaskSimpleFight::ProcessPed`, 14 (about 5 real: the rest are relocation lines). The DWARF has two
  currentCombo references, in the block and attack arms, as Android's text does; written so, 138 (zero register
  lost, and currentCombo worked out per arm, not before the chainsaw test as the original does). Left as ch20 and
  ch23 had it.
- **68dc60** `CTaskComplexKillCriminal::CreateFirstSubTask` (R), 21. The DWARF has `int bProbabilityOfChase` (line 1530,
  0 then the random number) that Android's text lacks, and three lines after it with no code. Declared and used in
  three ways: no change to the dead model-index store. Noted on the draft.
- **6669d0** (47): solo22 read its DWARF an hour earlier, unchanged; not retried. **5f1fa0** (71, R): Android's DWARF
  says CMaths::Min/Max are what's inlined; the original's store-in-both-arms form needs a Min body that breaks other
  functions (free3), so it's the PC's Maths.h that differs, not this function; not retried.
- Not mine: 436540 (carctrl, zsrv's #27), 6ed9a0 (WaterLevel, zyqvolt's #287), 4e7990 (audio, zyqvolt), 5d8980
  (heavily tried; its remaining difference is a block layout cl never produces).

## Next

The ranking's table, with every draft, is in solo29's scratch folder (rank.txt). 6d05e0's last two stores are worth
one more look from someone who can see why cl duplicates a store into two arms; nothing else here is in sight.
