# 2026-11-14: the original's DWARF against the count drafts (dlocals)

**Done.** Followed #2367's rule (compare a count draft and its inlined helpers with `../gtasa-android/tools/locals.py`
before probing) on the drafts whose comments record a symbol or C2-temporary count: PrintMap (575130),
CreateRoadsignAtomicA (6feda0), CRope::Update (557530), pluginEnvMatStreamWriteCB (5d8cd0) and PreprocessHierarchy
(4c8e60), and read the DWARF of GetIsLineOfSightClear (5f5a30), CCover::Update (6997e0), CInformGroupEventQueue::Add
(4b7cd0) and GetControllerSettingTextKeyBoard (52fe10) without changing them. Notes went into the five claimed drafts'
comments. No draft matched and no tag was removed.

**Learned.**
- None of these has a dropped local behind its count. PrintMap is PC-only (Android's is empty; Menu_MapRender's DWARF
  has nothing ahead of the section loop that ours lacks), and ProcessLookAroundCam (45d760) has no Android symbol.
  CreateRoadsignAtomicA's DWARF is ours local for local (matColor is a CRGBA, which moves nothing). CRope::Update's only
  extra local, `bCheckController`, is Android's touch-screen crane control. PreprocessHierarchy's pAtomic1/pAtomic2 are
  Android's LOD pair. GetIsLineOfSightClear's DWARF is ours, and the helper with a named local
  (ComputeEntityBoundingBoxPlanesUncachedAll's `corners`) is a call on PC. CCover::Update's helpers with locals
  (ShouldThisBuildingHaveItsCoverPointsCreated, RemoveCoverPointsForThisEntity) are calls on PC too.
- Inlined helpers count only where PC inlines them: check the draft's asm for a `call` to the helper before adding its
  DWARF locals.
- The line table still says something about statement shape where the DWARF has nothing: CreateRoadsignAtomicA has one
  row per vertex for its copies, scales and adds, and one line per switch case.

**Next.** Of dconst's list, the drafts with DWARF-only locals that Android's text declares but never reads
(6513a0's fCurrTime/fTimeStep, 6af420's pModelInfo, 6ed9a0's fTimeWidthMult, 738b20's vecTestPos, 40cba0's pToLoad and
txdIndex) weren't tried here. 6a8c00's unused vecOldMoveSpeed had already been tried there (its difference is stack
slots).
