# 2026-11-14: the drafts freed at 15:05, and sub_5d8590 (solo65)

**Done**
- Checked the game drafts in `rank-drafts.py`'s ranking against the last 12 hours of commits, journal notes and issue
  comments. Free at 14:05: none outside the held files. At 15:05 `CMenuManager::PrintMap` (575130) and
  `CVehicleModelInfo::PreprocessHierarchy` (4c8e60) came free, as solo63 said. `sub_5d8590` (5d8590,
  CustomCarEnvMapPipeline.cpp) was free too, as its last note was from 2026-11-13 and the 14th's mentions were rankings.
- 5d8590: 60 -> 38 masked instructions, 443 -> 36 bytes, now the original's size. With the frame's offsets masked
  (`--stack`) it's 0: only stack slots are left. What did it: the inverses written out at each use, so they're C2's
  temporaries kept with `fst`; `CMaths::Abs` for the `fabs` calls, which gives the `-=` arm's `fsubr [fOffsetU]`;
  vecForward copied whole by CVector's RwV3d constructor (`lea ecx, [ebp+10h]`); and four sector variables, as
  frame-model.py `original` had one nSectorX at two of the original's offsets.
- 4c8e60: read against the DWARF and line table. The DWARF has no vecPos (`= CVector(pMatrix->pos)`), but written that
  way cl forwards the copy (40 -> 73), and libGTASA keeps a dead copy of that temporary too, so the named local stays.
  frame-model.py `whatif` says what the first loop's slots need. Comment updated, no code change.
- 575130: six more statement forms, none better than 8. Comment updated.

**Learned**
- An inverse the original keeps on the x87 stack with `fst` and then reuses from its slot is the division written at
  each use, not a named local (docs/symptoms/2026-11-14-1525).
- `x -= fabs(d)` with the double fabs loads x first. A float abs (`CMaths::Abs`, `fabsf`) gives `fsubr [x]`
  (docs/symptoms/2026-11-14-1526).

**Decided:** all three stay drafts. 5d8590's new forms are the natural code its asm shows, so they get no FAKEMATCH.
There's no Android text to compare against, as the function is PC-only.

**Next:** 563950 and 455000 come free at 16:15. 5d8590's slots: whatif needs nSectorY one reference ahead of
nSectorX, and MapPos ahead of vecMove.
