# 2026-11-13: fml8, FAKEMATCH tags read through the logging compiler (the issues fml5 and fml6 didn't reach)

**Done.** Took the issues the earlier log passes (#2257, #2258) didn't reach. Skipped pad-count issues (#2104, #2101,
#1689, #1270), #811 (CPad), and those whose units our open PRs #2257/#2258 touch (#1712, #917, #877, #779). Each
other workaround was logged with and without it (`logging-cl.py ... /d2Fg`, VC6's for RenderWare, after merging main
for #2254's commute lines).

| issue | function | what the log shows | outcome |
| --- | --- | --- | --- |
| #551 | `CHandObject::ProcessControl` 59ec40, `PreRender` 59ecd0 | frame: named matrix `refs=3`, Android's `$T` `refs=2`; the original has three `lea`s of the slot (#2258's rule) | untagged |
| #1807 | `CEntity::RegisterReference` 571b70 | blocks: with Android's test of the global, `retarget known` sends every break past the final test; with the copy they go to it, as the original's do | untagged (symptom of this time) |
| #1196 | `CAERadioTrackManager::UpdateRadioVolumes` 4ea010 | blocks: an empty case 0 is gone by `order regs`; with a dead store it's a block there, so the switch keeps its test | untagged, the value a guess (symptom of this time) |
| #1937 | `VectorMultVector(s)`/`VectorMultPoint` (bavector.c) | VC6 commute: bare `scale * matrix->right.y` is turned round by the `lower` swap (scale loaded, member the memory operand); only a `paren` on the member keeps it first | open |
| #1915 | `RwD3D9SetLight` 7fa660 | VC6's log has no block-layout lines yet | open, not logged |
| #1803 | `CQuadTreeNode::GetAllMatching`/`ForAllMatching` by point | FindSector weighted 90 with the while, 66 with Android's for (its increment leaks frequency 4.5 onto the call); it needs early >= ~102 (90) to stay a call after a for | open |
| #1766 | `CLoadingScreen::GetClockTime` 590280 | sched: the bracket's `#615` node raises the fmul's height 2 -> 6, past `mov al, bRealTime` (5); `time` is used twice, so no single-use local can be that node | open |
| #1731 | `CTaskComplexKillPedOnFoot::CreateFirstSubTask` 62b490 | IsGangType early=20, weighted 71 (frequency 0.116) without the second test, 125 (0.060) with; a call needs frequency <= 0.110, so any one more level would do | open |
| #1095 | `CPedGeometryAnalyser::IsWanderPathClear` 5f2f70 | frame refs logged for both forms; nothing natural found | open |
| #1082 | `CPopulation::PickRiotRoadBlockCar` 6144b0 | not settled: the index test isn't from GetMember (plain) | open |
| #1067 | `CPedStuckChecker::TestPedStuck` 602c00 | frame: the store's slot is pEntity's (`[esp+30h]`, address-taken) | open |
| #798 | `CClouds::VolumetricClouds_Create` 715f40 | allocator: Android's `pos = ms_vc.pos[i]` makes an address range for `&ms_vc.pos[i]` (prio 200), which sends `n` to memory and the zero to edi (771 bytes) | open |
| #788 | `CRope::Render` 556800 | unrolling isn't logged | open |

**Learned.** Two symptoms of this time: `retarget known` threads breaks past a later test of the same global but not
of a local copy of it, and a case with its own test that does nothing held a statement C2 deleted after lowering the
switch.

**Helpers** (in `build/fml8/` of the worktree): `lc.sh <tag> <source>` (logging compile with the game's or
RenderWare's flags, a `/FAsc` listing beside the log).
