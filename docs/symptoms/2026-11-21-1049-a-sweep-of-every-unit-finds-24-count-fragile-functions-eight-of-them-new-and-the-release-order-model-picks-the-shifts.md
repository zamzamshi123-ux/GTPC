# A sweep of every unit finds 24 count-fragile functions, eight of them new, and the release-order model picks the shifts

Family: tools

**Symptom:** the list of [count-fragile functions](../decompiling.md#count-fragile-functions) (and crO's `cwprobe.py`,
[11-21-0444](2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md))
was collected by hand, from functions that broke. A header change can flip a function nobody has seen flip yet, and the
list says nothing about which keys sit in the precompiled header and which in the unit's own include stream.

**Try:** sweep every unit, with the release-order model choosing the shifts. crU (2026-11-21, on a03c3a4b8) did it with
scripts in `~/.cache/gtasa-pc/research/crU/bin/` that only drive run-tool's `logging-cl.py` and `try-func.py`:

- **One logging compile per unit** (all 463 cl 13 and VC6 units, serial, 49 minutes) keeps each function's constant
  table. crB's model (11-20-0038) says a function's bytes follow only the order its `refs=0` temporaries are released in,
  sorted by key mod 64, newest id first. A symbol's key is its serial and moves with a shift. A constant's key is its
  value and stays put. So each table splits the 64 shifts into order classes. 15330 of the 18636 rows have a table, and
  2779 of those get more than one order over the 64 shifts.
- **Walk out from 0.** For each function, go each way from shift 0 to the first class whose verdict isn't known, and
  try-func one shift of it. Per unit, a greedy hitting set picks a few shifts that cover every function's next class, and
  one `try-func.py SOURCE` run gives every function's verdict at once. Each round goes one class further where the last
  one kept. Every unit also gets shifts ±1 in both modes (below), to catch effects the model can't see. Six rounds and a
  full sweep of TaskPolice.cpp took 8162 compiles at 12 jobs (2056 s, 34 minutes). A seventh round would have needed 265
  compiles, all for functions that had kept at every class tried so far.
- **Two kinds of shift.** `u` is crO's pad ahead of the PCH, so every symbol moves. `o` moves the unit's own stream
  only: `GTASA_PCH_FILE` set to `precompiled.h`'s text plus an `#include` of a pad at its end (N-1 `extern int`s for a
  shift of N, the include itself being one more), so the PCH's symbols keep their numbers. To check it, a logging
  compile of carctrl.cpp under `o5` moved all 52 of its symbol keys by exactly 5. One of CutsceneMgr_overlay.cpp under
  `o5` moved its 30 PCH keys (CStreaming's, CAnimManager's, CCutsceneMgr's, serials 6024 to 9894) by 0 and its own keys
  by 5. The PCH's last symbols are loadingscreen.h's (13461), and the units' own streams start at about 13532
  (obrstr.cpp's `obrstr` is 13532), so a key below 13500 is a PCH key.
- **Checked:** crO's `cwprobe.py --full` on the same tree, for the 17 functions it knew. The model's classes never
  disagreed with the measured marks (0 conflicts), and the windows the walk found are the measured ones. The own-stream
  windows the model predicted for the three functions with a PCH key were the ones `cwprobe.py --own --full` measured.

The list (`-a..+b` = symbols that can go ahead of every key, shifts -31..+32 as cwprobe prints them):

| function | unit | top-of-file room | own-stream room | keys |
|-|-|-|-|-|
| 5f8180 `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` | PedGroup.cpp | **-5..0** | same | 1 own |
| 55a780 `CStats::ConstructStatLine` | Stats.cpp | **-5..0** | same | 56 own |
| 52fe10 `CControllerConfigManager::GetControllerSettingTextKeyBoard` | ControllerConfig.cpp | **0..+2** | same | 38 own |
| 4e6f60 `CAEPoliceScannerAudioEntity::PlayLoadedDialogue` | AEPoliceScannerAudioEntity.cpp | **0..+11** | -15..+11 | `AESoundManager` in the PCH, `s_SlotState` own |
| 4e6c30 `...::FinishedPlayingScannerDialogue` | AEPoliceScannerAudioEntity.cpp | -21..+27 | same | 1 own |
| 430050 `CCarCtrl::GenerateOneRandomCar` | carctrl.cpp | **-4..+4** | same | 2 own |
| 51a740 `CCam::Process_DW_HeliChaseCam` | Camera.cpp | **-4..+8** | same | 2 own |
| 518500 `CCam::ProcessArrestCamOne` | Camera.cpp | -31..+6 | same | 3 own |
| 51b120 `CCam::Process_DW_CamManCam` | Camera.cpp | -10..+32 | same | 1 own |
| 51b850 `CCam::Process_DW_BirdyCam` | Camera.cpp | -11..+17 | -19..+17 | `CVector::CVector` (8075) in the PCH, 2 own |
| 710d50 `RenderStencilShadowVolumes` | StencilShadows.cpp | -13..+11 | -13..+25 | `TempBufferRenderIndexList` in the PCH, `TempVertexBuffer` own |
| 5bd830 `cHandlingDataMgr::LoadHandlingData` | Init_overlay.cpp | -31..+11 | same | 4 own |
| 4e4840 `CAEPedSpeechAudioEntity::LoadAndPlaySpeech` | AEPedSpeechAudioEntity.cpp | -31..+15 | same | 1 own |
| 4c2610 `CEventHandler::ComputePotentialPedCollideResponse` | EventHandler.cpp | -31..+15 | same | 1 own |
| 6f8170 `CTrain::AddNearbyPedAsRandomPassenger` | train.cpp | -31..+26 | same | 1 own |
| 49b6a0 `CShopping::LoadStats` | shopping.cpp | -31..+30 | same | 3 own |
| **443de0** `CGangWars::UpdateTerritoryUnderControlPercentage` (new) | gangwars.cpp | -27..+32 (differs at +35, +36) | same | `CTheZones::NavigationZoneArray` |
| **55d0e0** `SurfaceInfos_c::LoadAdhesiveLimits` (new) | SurfaceTable.cpp | -27..+32 (differs at +36) | same | 3 literals |
| **6240b0** `CTaskSimpleFight::FightStrike` (new) | TaskAttack.cpp | -17..+32 (differs at +45, +46) | same | `m_aComboData` |
| **68dc60** `CTaskComplexKillCriminal::CreateFirstSubTask` (new) | TaskPolice.cpp | -31..+23 (differs at +24) | same | 1 own |
| **8001e0** `_rwD3D9RasterSetFromImage` (new, VC6) | d3d9convrt.c | -31..+1 (differs at +2..+5) | no PCH | a literal |
| **7f3ea0** `_rwTextureOpen` (new, VC6) | batextur.c | -19..+11 (differs at +12..+44) | no PCH | 6 callbacks and free lists |
| **7f16c0** `_rwMatrixOpen` (new, VC6) | bamatrix.c | -31..+5 (differs at +6..+29) | no PCH | `MatrixMultiply`, `matrixFreeList` |
| **749f70** `RpClumpClone` (new, VC6) | baclump.c | **-4..+32** | no PCH | `clumpTKList`, `ClumpAtomicCloneAndAttach` |

- **Not count-fragile:** UpdateCarAI (41da30) keeps at all 64 top-of-file shifts and at own-stream ±1. CCarCtrl 42f3c0
  kept at all 42 shifts the sweep gave carctrl.cpp, in both modes. What breaks them is the order
  `FindPlayerCoors` is declared in (#3690, crS: PedIntelligence.h in the PCH without player.h ahead of it). A pad can't
  find that, so they stay on the list by hand. Check them after any header move or PCH change.
- **Cascades:** at +42, seven more AEPoliceScannerAudioEntity.cpp functions (4e6dc0, 4e6e00, 4e6e90, 4e6ed0, 4e71b0,
  4e7590, 4e7630) differ only by a reference "from another function", 4e6c30's statics. At +10 and +11, carctrl.cpp's
  4341c0 and 435830 do the same after 430050. Their own bytes keep.
- **VC6 doesn't follow the model:** 8001e0's and 749f70's bytes change at shifts whose release order is the base one,
  so the four RenderWare units were swept at all 64 shifts. Only a RenderWare header or source edit can move them: their
  windows matter for anyone editing `src/RenderWare/`.
- **Left open:** about 170 order-varying functions in 106 units kept at every class tried, over six rounds. They're
  probably order-tolerant, but they weren't swept to the end.

The list and windows are in `~/.cache/gtasa-pc/research/crU/fragile.json`, and crU's copy of `cwprobe.py` reads it
(`--own` sweeps own-stream shifts). Re-run the sweep after a big header or PCH change: the logs take 49 minutes, then
`cwscan.py plan` and `cwsweep.py` go round until the plan is empty.
