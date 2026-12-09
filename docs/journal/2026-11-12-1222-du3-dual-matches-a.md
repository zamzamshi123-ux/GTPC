# Rewritten functions in Game/A* to Game/M*, after the patched Steam rows (du3, batch a)

**Done:** ran `dual.py --nonmatching` on the 26 unclaimed drafts in config/rewritten.csv in units Game/A* to Game/M*
(config/functions.csv's unit, Audio left out), now that #1971 gave the patched ones Steam rows.

- `CTaskComplexSeekEntity<CEntitySeekPosCalculatorRadiusAngleOffset>::CreateSubTask` (496270), one of st1's seven where
  VC10 already gave Steam's bytes: matches outright with cl 13 too once script9.cpp's explicit instantiations are gone,
  so accepted as matching, as du1 did ProcessForDisplay. `CreateNextSubTask` (496080, not rewritten) then matches in
  script10.cpp's form. `ControlSubTask` (496760) stays a draft, but is compiled for ComputeSeekPos's copy, with the
  attach test before the boat test as script10.cpp's copy has it.
- `CRadar::DrawEntityBlip` (587000): VC10 matched already; cl 13 went from 81 bytes off to 15 with the map runway's
  direction bracketed (a FAKEMATCH, #1873's kind, to tag when it's accepted). The runway lights' scheduling is left.
- `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0): Android's `z += 0.3f - BoundBoxMin.x` and the removal-range
  flag set first take VC10 to Steam's bytes up to the barrier loop. cl 13's frame is still 0x18 larger.

**Learned:** explicit instantiations change the inliner's scores for a template's members (symptom 1222); VC10's
differences from a certain Steam pair can find source fixes in a draft whose cl 13 diff is all frame offsets (symptom
1222).

**Decided:** left, with reasons:

- `rwD3D9RasterRenderGeneric` (4cad90): VC10 matches, but cl 13 passes its arguments in other registers because
  `rwD3D9RasterCopyQuad` (4caae0, not rewritten) doesn't take the raster in eax. It needs that draft first.
- `CCam::Process_DW_PlaneCam2` (51cc30): VC10 matches; cl 13 is 18 bytes off in the scheduling of `src = dst + fwd *
  ...`'s copy (operand orders and `float * CVector` don't help). Camera.cpp left unchanged, as CamManCam has no pad.
- `CWorld::TestSphereAgainstSectorList` (566140): 15 bytes off in cl 13's frame; none of the ten declaration orders of
  its four class locals tried changed cl 13, and VC10 stayed 537 to 547 bytes off.
- `ProcessCommands2500To2599` (47a760): a script command handler, zyqvolt's. 415cf0 and 4165b0: zsrv's Collision.cpp
  drafts. The others are off on both sides by hundreds of bytes.

**Next:** CreateRoadBlockBetween2Points' barrier loop (Steam keeps that Gap in the dead parameter's slot); CopyQuad's
register convention, which would unblock 4cad90.
