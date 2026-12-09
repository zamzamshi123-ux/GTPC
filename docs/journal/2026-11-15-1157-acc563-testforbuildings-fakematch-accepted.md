# 2026-11-15: TestForBuildingsOnTopOfEachOther matches with #2626's late-folded reader, as FAKEMATCH #2631 (acc563)

**Done:** 563950 `CWorld::TestForBuildingsOnTopOfEachOther(CPtrList &)` is accepted with the reader #2626 found
(docs/symptoms/2026-11-15-1112-*), placed where libGTASA's rows stop (World.cpp 4740-4749, the inner loop between
posn2 and GetNextPtr), and tagged FAKEMATCH #2631 because the original's text there is unknown, the same way #2610
took 455000. With it, every World.cpp function matches.

- The reader reads better with a model info pointer than the comment's `int32` cast: `CBaseModelInfo *pModelInfo`
  set from `CModelInfo::GetModelInfo((uint16)pEntity->m_nModelIndex)` or NULL, printed with `%p`, gives the same bytes.
  The `(uint16)` cast stays: GetModelIndex is signed here, and the original zero-extends.
- The draft's long history comment (escape forms, `while (0)`, DebugLog, volatile) went with the `#ifdef`; it's in git
  history and in #2626's symptom. 566510's note is shortened to what still holds.
- Checks: `build.py` matches; `try-func --all` 0 failed; `build.py --nonmatching` builds; check-relocation shows only the
  9 known Radar bytes.
