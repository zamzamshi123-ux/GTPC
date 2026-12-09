# 2026-11-14: the top of rank-drafts.py's ranking after #2435 (solo46)

## Done

Ran `tools/rank-drafts.py` on main after #2435 (132 drafts). The game drafts in the top 20, count of differing
instructions first: 5d8980 IsEnvirinmentMappingSupprted 1, 45d060 sub_45d060 1, 6cf1a0 CTrailer::SetupSuspensionLines 1,
4e7990 GetMovieMedia 1, 5ea220 IsApproachable 2, 612f90 ChooseCivilianOccupation 2, 720640 CSkidmarks::Render 2, 627600
LookForTarget 2, 6d05e0 CalculateDriveAcceleration 2, 4cc970 _rxD3D9VideoMemoryRasterListRestore 3, 512b10
Process_AttachedCam 4, 588050 CRadar::DrawBlips 4, 5ef710 RestoreStuffFromMem 4, 4e2ee0 CAEPedAudioEntity::Service 5,
70e1c0 Set4Vertices2D 7, 629920 CTaskSimpleFight::ProcessPed 7, 6997e0 CCover::Update 8, 6feda0 CreateRoadsignAtomicA 8,
5105c0 Process_M16_1stPerson 8, 5f8900 ComputeResponseLeaderEnteredCar 8. The line-diff scan of every game draft
(`line-diff.py --drafts`) has no draft whose Min/Max rows differ from the original's in form: the five `hdr Maths.h`
hunks are the two headers' line numbers, and TestSphereTriangle's (zsrv's) are Sqr, Sqrt and Abs.

Worked, none matched:

- **6d05e0** (2): the DWARF puts fMult, fScale and fVal in a lexical block from the gear test to before the speed limit,
  and has no pGear, fLimit or fBoost. The speed limit is now Android's two written-out arms with `MIN(1.0f, ...)` (no
  CMaths::Min is inlined there), the same code as the pGear/fLimit form. 120 variants of fMult's literal and placement,
  with and without the block, don't move the home's store into the first two arms.
- **720640** (2): the scheduler log has the three loop pointer steps tied at prio 5120, issued in block order; 47
  statement orders don't change it (new symptom file).
- **5d8980** (1): ten more spellings of the last flag as a byte of its own; cl folds the movzx in all.

Read and left, as earlier passes cover them and nothing new applies: 5ea220 (the DWARF confirms the DotProduct form
zsrv's clangcol pass gave it; a symbol count), 612f90 (solo41's), 627600 (the cross-jump of FIXED_RHS's `mov al, 3`),
45d060 (a scheduler region), 588050 (a commute rank, symbol count), 5ef710 (threading of GetSlot's NULL), 629920 (the
zero register and pPed), 6e7d40 (no line-table hunk at all; the copy order of the index moves). Skipped as others'
work: 6cf1a0 and 70e1c0 (zyqvolt, #281 and #300), 4e7990 and 4e2ee0 (audio), 512b10 and 5105c0 (zsrv's camr, 10:11),
4cc970 (RenderWare's d3d9raster), 6997e0 and 5f5a30 (DotProduct and Magnitude ranks, which wait on Vector.h).

## Learned

- When loop pointer steps come out in another order at a loop's end, read their `sched node` lines: equal priorities
  mean the block's own order decides, which statement order doesn't reach (docs/symptoms/2026-11-14-1035).
- DWARF lexical blocks can drop locals the draft carries (pGear, fLimit here) at no cost in code: check the locals list
  against the draft's declarations even when the draft's code is already right there.

## Next

The remaining top drafts are numbering and C2-internal ties (symbol ranks, loop pointer order, cross-jump lists); the
Vector.h ones (5ea220, 5f5a30, 6997e0) are worth a fresh rank after solo45's change lands.
