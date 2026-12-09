# 2026-11-14: Android's line table on block-layout drafts (lines)

**Done.** Read `tools/lines.py` (in ../gtasa-android) on the brief's six V2 candidates and the layout entries of
nearmiss/masked-rank.txt and branch-only.txt.

- `CGenericGameStorage::GenericSave` (5d13e0) MATCHES: the line table has the final `bCloseSuccess` test at 392 and
  FixPadsAfterSave at 395 at one indent, so the original returns early on failure; written that way the far-off
  ms_bFailed exit keeps its whole copy (symptom 2026-11-14-0023-*).
- `CWaterLevel::AddWaterLevelTriangle` (6e7d40): ThirdIndex is assigned after the inner if/else in the first two
  branches (inner test two lines after the outer one), as the draft has it; the third branch has one more line before
  its inner test, but ThirdIndex first there is 128 bytes. The arms are if-converted, so no arm order. Note added.
- `CPopulation::ChooseCivilianOccupation` (612f90): the 7/-1 select is at column 3 (two indents) with the closing brace
  eleven lines later, so the end isn't a plain one-indent `if`; not settled. Note added.
- `CRunningScript::ProcessCommands1900To1999` (46b460): 1900's store is one indent inside a positive test (compiles the
  same as the draft's). Too large for the tail merges in this pass. Note added.
- `sub_45d060` (replay.cpp) and `MainWndProc` (747eb0) have no Android code (replay.cpp is DWARF only; MainWndProc is
  PC-only). One-line notes added.
- Elsewhere: GenerateRoadBlocks (4629e0)'s outer else store has no row (line 0), so its place in the source isn't shown;
  CalculateDriveAcceleration's fMult arms have no rows either; readAudioStreams has no Android counterpart.

**Learned.** Columns are as good as line numbers: one tab per indent level, so a statement at depth d sits at column
d+1 and an `if` condition at d+5. That shows whether a statement is inside a test even where the test's arms leave no
rows (the early return in 5d13e0). Selects made by if-conversion carry one row for both arms, so they say nothing
about arm order. Line counts between rows include comments, so a missing line is weak evidence.

**Next.** A scan for drafts ending in `if (x) { ...; return a; } return b;` found only 470510 and 60dc50 (both held
elsewhere): `/home/owner/.cache/gtasa-pc/helpers/lines/tailscan.py`. Worth reading the line table for any draft whose
gap is which copy of an exit is kept.
