# 2026-11-19: dat4, PedIntelligence.cpp's and GenericGameStorage.cpp's `.data` from Android's definitions (#2746)

**Done:**
- **PedIntelligence.cpp** (item 3 of dat4's list, the `.data` half). The file's `.data` (8d2358-8d239c) has, in
  Android's order:
  - the acquaintance scanner's three periods;
  - `ms_ped_DM_Names[5]` and `ms_grp_DM_Names[1]`;
  - `ms_iDesiredMoveState` (`PEDMOVE_RUN`);
  - the six `LIGHT_AI_*` values;
  - `STEALTH_KILL_RANGE`.

  Ours defined seven of these, in three places and in another order. The other six are added with Android's values
  (the names, `ms_iDesiredMoveState`, and `LIGHT_AI_SCALE_MIN`/`_MIN_SEEN`/`_THRESHOLD_DIST`, which PC reads nowhere).
  All thirteen are now one block after `CEntityScanner::ms_iScanPeriod`. try-func.py on the file: 0 failed.
  `data-rows.py` placed the section and three of the names' strings (86c948-86c970, "m_steal.ped", "m_weak.ped" and
  "m_tough.ped", cut out of `asm/rdata/0086c8a8_unk_86c8a8.asm`). `asm/data/008d2358_unk_8d2358.asm` is gone.
- **GenericGameStorage.cpp:** Android's `TimeToStayFadedBeforeFadeOut` (1750, which Main.cpp's DoFade reads),
  `ms_BlockTagName` ("BLOCK") and `ms_WorkBufferSize` (`SAVE_WORK_BUFFER_SIZE`) are the file's `.data`
  (8d2bd4-8d2be4), in Android's order. `asm/data/008d2bd4_unk_8d2bd4.asm` is gone.

**Left:** PedIntelligence.cpp's `.rdata` (86c8a8). After the header constants, the original has Android's scanner
constants in Android's order, but there is a zero dword wherever Android defines a `const int`:
- `CEntityScanner::ms_iScanPeriod` and CAttractorScanner's two (86c8b4-86c8bc);
- each potential-collision scanner's `ms_iPeriod`;
- CSexyPedScanner's three;
- `CNearbyFireScanner::ms_iLatencyPeriod`;
- `ms_iStaticCounterStuckCount`, `ms_iNumCollisionFramesTolerance` and `CInterestingEvents::ms_iScanFrequency`.

PedAttractor.cpp's `.rdata` (86c3dc) has the same pattern, a zero for each attractor's `ms_iMaxSlots`.
cl 13 writes the value for every form tried:
- `const int X::y = 500;`;
- an in-class `static const int y = 500;` with `const int X::y;` outside the class;
- the same with /Gy /GX /MT /J.

A definition that has to be initialised at startup goes to `.bss` instead. So how the original came to have zeros
there is still unknown, and both sections stay asm.
