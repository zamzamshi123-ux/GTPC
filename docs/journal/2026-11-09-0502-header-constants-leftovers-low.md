# 2026-11-09: the leftover header-constant blocks below 84fc20

**Done:** 65 of the 89 blocks #1179 left below `84fc20` were placed and accepted by key: 340 initialisers, in two batches.
Every owner already had a file in `src/`. 28 of them needed Camera.h and/or handlingMgr.h. Most were placed by their
`.bss` (the unit's data on both sides, or on one side with the neighbour's block known) and the `.rdata` right after the
block's constants. Eight were placed by elimination between two placed neighbours, where Android's folder has exactly one
file between them. Frontend_PC.cpp's settings-version const `unk_865588` is now defined before Camera.h, so its constants
end without padding and its `MIN_HORIZONTAL_ACCEL` initialiser passes the data check.

**Learned:**
- Android's folders list files the PC `functions.csv` doesn't have (`autopilot`, `scriptdebug`, `stunts`, `EventCounter`,
  `DebugBugVisualiser`, `MapStats`, `ColPoint`...). That's why a block between two placed neighbours isn't always the file
  in between in `src/`: check Android's folder before eliminating.
- A file's `.rdata` has the strings its initialised tables point to *before* the header constants, and its code's literals,
  strings and vtables after them (docs/symptoms/2026-11-09-0502-a-files-data-table-strings-come-before-its-header-constants.md).
- The data check fails a header constant that is followed by padding in our object
  (docs/symptoms/2026-11-09-0502-a-header-constant-followed-by-padding-fails-the-data-check.md). handlingMgr.h emits
  `50.0f` before `3.6f`, while every original block has `3.6f` first.

**Decided:**
- carai.cpp's block (`8497a0`) is placed by its `.rdata`, but no file was started: SalihOPP has a claim on #24.
- The 23 other blocks are skipped with reasons in the PR: two or more candidates, or files with no unit.
- handlingMgr.h's order was left as #1177 has it.

**Next:**
- Swapping `HEADER_CONST_50`/`HEADER_CONST_3_6` in handlingMgr.h, with a full check, would probably let AEVehicleAudioEntity's
  `84cd70` accept.
- The skipped blocks need either more data (a matched function reading a unit's data next to them) or files for
  `scriptdebug`/`stunts`/the QuickTime audio file.
