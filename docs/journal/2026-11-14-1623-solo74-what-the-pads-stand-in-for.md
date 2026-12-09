# 2026-11-14: what the declaration pads stand in for (solo74)

Research pass over the six count-fragile pads, from main at 8a2129a77. Measured with `il-dump.py`, the logging compiler's
`constant` lines and `/FI` sweeps of 0-63 (`try-func.py ... --flags '/FI<N declarations>'`).

**Done:** two pads removed, by defining the files' functions in Android's order (its DWARF's `decl_line`s):
- **Init_overlay.cpp's InitPadN (#1600, 31 declarations), LoadHandlingData (5bd830):** decided by the `"DATA"` literal of
  its first `SetDir` (and other literals: the bad window moved when the order changed). Our file had
  `CAnimManager::Initialise` ahead of it and seven of Android's earlier functions (`Initialise3D`, `GameInit`,
  `InitialiseCoreDataAfterRW`, `Init1`, `ReadPlayerCoordsFile`, `Init2`, `CTempColModels::Initialise`) after it. In
  Android's order: no pad, matches at shifts 0-19, 21, 38-63. PC-only `D3DDeviceRestoreCallback` stays just ahead of
  `InitialiseRenderWare`. #1600 stays open for its `GetWaterAlpha` accessor; TaskPlayer.cpp's comment that names this pad
  is now stale (zyqvolt's file, left alone).
- **Stats.cpp's `struct D0`-`D16` (#1259), ConstructStatLine (55a780):** several literals, ours and the inlined
  `BuildStatLine`'s, which our file defined ahead of it with fourteen more that Android has after it. In Android's order:
  no pad, 37 of 64 counts (1 up, 2 down; it was 25 of 64, and also 1 up and 2 down at the pad's 17). Still fragile: a header change
  can flip it, and then a pad comes back.
- Symptom 2026-11-14-1623.

**Learned, the pads that stay:**
- **PedGroup.cpp's PedGroupPad0 (#1602), CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks (5f8180):** the
  unused temporary of `CTaskComplexSequence::CTaskComplexSequence` (kind 4, its function symbol) has to be let go after
  the unused constant 6's and before the constant 7's, so its number must be exactly 7 mod 64: the only window, one
  residue, which is why only one count of 64 matches. The constructor is declared in TaskBasic.h, so only the headers
  ahead of it count. The natural difference is TaskBasic.h itself: the original's `CTaskComplexSequence` enums are at
  TaskBasic.h:2073 (Android's DWARF; Android's header has 53 classes ahead of it), ours is at line 198 with 21 (mostly
  forward declarations). Android's include list and order for PedGroup.cpp (Events.h first, with EventHandler.h,
  ModelIndices.h, player.h, Weapon.h, Vehicle.h) put it at 26; `/DNONMATCHING` at 28. Nothing natural reaches 7, so the
  pad stays.
- **Camera.cpp's HandShakerPadN (#2482), CameraPadN (#2103), ArrestPadN (#2205):** taking all three out, the matching
  build has CamManCam and ArrestCamOne right and only HeliChaseCam wrong (gHCM at 47); under `/DNONMATCHING`, which
  adds the drafts' declarations and bodies, all three match with no pad (symptom 2026-11-14-1624). So the pads stand in
  for the drafts (CamControl, Process_AttachedCam, Process_DW_BirdyCam, Process_M16_1stPerson). For the maintainer: one
  pad of 30 declarations ahead of `class CHeliCamSettings;`, with HandShakerPadN and ArrestPadN gone, matches all three
  (17-19 and 24-36 do), but that retunes CameraPadN, so it isn't in this PR. The file's order is far from Android's
  (47 functions ahead of ArrestCamOne that Android has after it, 39 the other way); a reorder would also have to keep
  the statics' guard numbering of the "defined last" globals, and Camera.cpp's large functions are SalihOPP's, so it
  wasn't tried.

**Decided:** reorders only where the whole file then matched at every count with no pad. No other pad touched.

**Next:** Camera.cpp's pads should go as its drafts match; PedGroup.cpp's needs TaskBasic.h's missing classes, which
would flip other pads, so it's a header-audit job.
