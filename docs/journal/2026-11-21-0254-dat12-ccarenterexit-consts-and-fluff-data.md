# 2026-11-21: dat12, CCarEnterExit's constants and fluff.cpp's scroll-bar data (#2746)

**Done:**
- **TaskCarUtils.cpp:** 86f0f8-86f10c is Android's five `CCarEnterExit` constants (TaskCarUtils.cpp:38-42) in
  Android's order. PC's code reads only `ms_fMaxSpeed_CanDragPedOut` and `ms_fMaxSpeed_PlayerCanDragPedOut`, which
  were declared already and reached through aliases. The other three are declared in TaskCarUtils.h as Android has
  them. Two count-fragile units read that header, PedGroup.cpp (5f8180) and train.cpp, and both still match:
  static member declarations nothing uses cost them nothing.
- **fluff.cpp:** 8d5890-8d5b98 is fluff.cpp's `.data` ahead of `TrailIndices`. It holds Android's `ScrollCharSet[295]`
  (fluff.cpp:21, the same bytes), then ten PC-only char arrays of the scroll bars' messages ("MAIN EVENT TONIGHT: CAR
  RACING . . .", the Hyman Memorial Stadium text, "THE TIME IS 12:34", "12:34", ". "). Each is 4-aligned in `.data`
  and nothing reads any of them, so they're arrays, not literals. Their names are invented from their text (#3299).
  `data-rows.py --grow` checked all 0x308 bytes in front, the 4 zeros at the end included.

Two asm files are gone.

**Tried, not kept:** DamageMgr.cpp's `DAMAGE_ENGINE_THRESHOLD` (Android's `static const float`, 220.0f), which is the
original's 871644. cl 13 drops an unused `static const float`, so the bytes come out 0. Only an `extern` would keep it,
a form neither binary backs, so it stays in asm.

**Gates:** see the pull request. data-coverage.py on 4e5db9a08 and after: `.rdata` 0xfe2 bytes in 48 files to 0xfce in 47, `.data` 0xaad in 30 to 0x7a5 in 29.
