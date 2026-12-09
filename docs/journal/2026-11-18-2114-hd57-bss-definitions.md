# 2026-11-18: hd57, `.bss` defined in the original's order for 18 game files (#2746)

**Done:**
- 18 game files' own `.bss` defined so that the precompiled header lays it out as the original has it, and placed with
  `data-rows.py bss`, which placed 127 sections in 29 runs, 0xc5ac4 bytes of `asm/bss`:
  - **replay.cpp** (97f668-a43240, 0xc3bd8 bytes with `CReplay::Buffers`): its 60 globals with labels, which were
    externs, are defined in the reverse of the original's order with their labels as names, and `Camera.h` is included
    first so that `MIN_HORIZONTAL_ACCEL` comes first of the header constants. remote.cpp's row gives back the 5 bytes of
    fill that were replay's (97f668-97f66c);
  - Debug.cpp: `gString` and `gString2` (Android's Debug.cpp has them);
  - Gangs.cpp: `CGangs::GangAttackWithCops` (Android's), PedIntelligence.cpp: `CDecisionMakerTypes::m_pPedDecisionTypes`
    (Android's), PlayerPed.cpp: `CPlayerPed::bHasDisplayedPlayerQuitEnterCarHelpText`, AEAudioUtility.cpp:
    `unk_b610f8`, which were only declared;
  - reordered: CollisionPlugin, Entity, fxEmitter, CustomRoadsignMgr, CustomCarPlateMgr, Object, MenuSystem,
    PedIntelligence;
  - `Camera.h` first, for the header constants' order: AEScriptAudioEntity, script4, script13, Physical, Object,
    MenuSystem.
- Placeholders in IDA's style where the original has bytes nothing refers to and no name comes from Android or the DWARF:
  replay.cpp's `unk_97f668`, `unk_97f66c`, `unk_97f67c`, `unk_97faf0`, `unk_97fafc`, `unk_97fb10` and `unk_a4308c` (the
  last `= {0}`, so that it comes after `Mode` and before the header constants), Debug.cpp's `unk_b717d0`,
  ControllerConfig.cpp's `unk_b70178`, PedFight.cpp's `unk_c09898`, PlayerPed.cpp's `unk_c0bc14`. Their types are only
  their sizes.
- `data-rows.py`: a file's own section was left alone when its source had the word NONMATCHING anywhere, comments
  included; it now looks for a `#if`/`#ifdef`/`#ifndef`/`#elif` on NONMATCHING. That placed 108 sections already found
  with the original's bytes (Camera.cpp's function statics, streaming.cpp's, specialfx.cpp's, RenderWare's
  baworobj/batextur/rpuvanim).
- `try-func.py` on every file edited: 0 failed (ControllerConfig.cpp's 52fe10 included).

**Learned:**
- **What moves a symbol to the end of the precompiled header's order: a reference before its definition.** Under `/Yu`
  the plain globals come out in the reverse of the order each was first touched, a definition or a reference in code,
  an inline function's body in a header included before the definitions too (even one never called). Tried on a test
  file: `struct S {static int a, b, c, d; static int gc() { return c; }}; int S::a, S::b, S::c, S::d;` gives d, b, a,
  c. References made inside the precompiled header don't count: the same with S and the inline in the header gives d,
  c, b, a. So in the original, whose headers were in its precompiled header, it's the reverse definition order of the
  `.cpp`; in ours, a header's inline that reads a static puts it last, and no definition order moves it.
  That's what stops streaming.cpp (`CStreamingInfo::ms_pArrayBase`, `ms_disableStreaming`, `ms_aInfoForModel`,
  `ms_numModelsRequested`, `ms_pStreamingBuffer`, `ms_streamingBufferSize` are read by Streaming.h's inlines, and the
  original has `CurrentGangMemberToLoad` ... `ms_bIsInitialised` touched before them), AnimManager.cpp
  (`GetNumAnimAssocDefinitions` reads `ms_numAnimAssocDefinitions`, which the original has first) and ColStore.cpp
  (`ms_pColPool`). Those need the inlines' bodies out of the headers, which moves every unit's counts: not done.
- The dynamically initialised header constants come in include order: where `handlingMgr.h` comes in before `Camera.h`,
  `MIN_HORIZONTAL_ACCEL` is last instead of first.
- cl gives a `short` 4 bytes' alignment in `.bss` (`short a; short b;` at 0 and 4), and a `char` after a `short` packs
  (`short; char; char` at 0, 2, 3); an array of 8 bytes or more of class type is 8-aligned, a single object isn't.
- Several files have 4 bytes nothing refers to at the end of their plain globals, just before the header constants
  (Debug.cpp b717d0, ControllerConfig.cpp b70178, PedFight.cpp c09898): something the original's headers define, perhaps.
- Not done, and why: IKChain.cpp's `g_ikChainMan` is 8-aligned at c15448 while its section starts at c1542c, which our
  BoneNode.cpp's section (0x4c0c bytes, to c1542c) leaves no room to explain; TempColModels.cpp's
  `ms_colModelCutObj` array is at +0x34 in the original, 4-aligned, where ours 8-aligns it; Main.cpp's
  `TimeStartedCountingForFade` is at c16ee0 in the original, in another file's `.bss`; script.cpp's
  `CTheScripts::UpsideDownCars` likewise (a4892c).

**Gates:** see the pull request.

**Next:** the other files of the sweep (bss-order.py over every game file whose `.bss` differs) with one or two symbols
out: garages, Radar, Coronas, glass, Clock (two touched by its header), and the header-inline cases above if moving the
bodies can be done without moving the count-fragile functions.
