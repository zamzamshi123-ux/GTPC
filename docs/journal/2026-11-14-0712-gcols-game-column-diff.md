# 2026-11-14: gcols, a whole-unit r15c line-table diff for the cl 13 game drafts

**Done**
- A tool (outside the repo, `~/.cache/gtasa-pc/helpers/gcols/`) that compiles each game draft's WHOLE unit with
  Android's r15c clang and libGTASA's flags, through a prelude for MSVC-isms (-fms-extensions, `__forceinline`,
  calling conventions, `_stricmp`, the Platform SDK headers under lowercase names with winnt.h's `__asm` blanked, the
  NDK's runtime headers first). 58 of the 61 units with game drafts compile; osw.cpp (MS asm) and d3d9raster.c (C,
  PC-only) don't. 82 of the 96 drafts have a libGTASA function to compare with; the rest are PC-only.
- Each draft's rows are lined up with libGTASA's: our multi-line statements folded onto their first line, lines paired
  by votes from matching runs, columns compared by RANK within a line (so `if(`, spacing and tabs don't count), and the
  runs diffed into `row` (a line only one side has), `col` (expression shape) and `hdr` (inlined headers) hunks.
  The ranked list is in nearmiss/game-column-diff.txt; a line-0 count (W2) and a header-shape summary come with it.
- 6af420 `CAutomobile::PlaceOnRoadProperly`: libGTASA has both second tests' bodies at line 0 (mobile wrote them
  twice, Android's nested if/else), but cl 13 gives 0x57b bytes with that against the original's 0x4f0, so PC has one
  body. Noted in its comment; symptom 2026-11-14-0712.
- 4e2ee0 `CAEPedAudioEntity::Service`: every clamp is at a single column in libGTASA (513:20, 519:22, 533:12, 480:13),
  so the original used a macro for them (W3), not the hand-written ternaries. Noted in its comment.

**Read but no new lead:** 627600 (the angle wraps are one-line ifs in the original; nothing else I could act on), 4e3a00 (the greeting
ternaries sit at columns 6 and 29 on lines five apart: a different text, not worked out), 5618d0 (the original's
CMaths::Min spans two header lines, 215:9 then 216:3, and SetTimeStep is one line with two columns, Timer.h:91:47/101;
the pause test has one column fewer than ours), 6997e0 and 4b7cd0 (already read the same way), 6e1a60 (PC differs),
4619c0 (the AlongLine sum has 3 columns where ours has 5: the original's expression is different, not worked out).

**Caveats:** most drafts have been through Android's line table by hand already (solo16, lscan, gline); the tool's
`row` counts are inflated where long runs of one-column lines pair badly, and many hunks are mobile-only code.
