# 2026-11-16: asm23, fm2's and fm3's column-gap check run over the game drafts' own lines

**Done:** compared each line of the free game drafts that has libGTASA rows against the original's rows. That was 15
drafts: 40c6b0, 42de80, 457410, 4c8e60, 527fa0, 5dad00, 5f1fa0, 60dc50, 629920, 6513a0, 70a960, 70e1c0, 70e2d0,
714650 and 738b20. For the files line-diff can't compile in Android's unit, a few substitutions and a prelude made
them compile, as asm21 did. CamControl took about 20 probe globals.

I didn't take zsrv's live claims (4629e0, 4c4570, 63e990, the Vehicle.cpp drafts) or zyqvolt's audio drafts. I also
skipped the drafts with no Android definition (45d060, 4dfe30, 4e7990, 710d50, 745920), PrintMap (Android has a
stub), 5d9900 (the OpenGL pipeline is a rewrite) and 4caae0.

A script (scratchpad asm23/opseq.py) compiled our text with r15c, read each line's rows with their instructions, and
compared three things against libGTASA's rows:

- the order of the operations by column: adds, subtracts, multiplies, divides, conversions, compares and calls, with
  and without the loads;
- the column gaps of float lines;
- the small gap shifts that a bracket would leave.

**Result:** no backed change lowers a draft's masked count, so no code changes. Notes went in by three drafts:

- `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0, 23 masked): each OffsetWidth1 line has
  `MainVec.x * mat.yy` first (484/497/510:41). Each TotalSize line is `LengthXProj * SizeBBX * 2.0f` (466:34, :44),
  and these locals are plain `float` in the DWARF. All of them together leave it at 23.
- `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, 116): fTimeleft's whole right-hand side is bracketed (2583:15
  conversion, :16 load). With the bracket and with `1` for 2377's 1.0fs, it is still 116.
- `CCarCtrl::PickNextNodeRandomly` (42de80, 292): TimeToGetToNextLink is `(1000.0f / ActualSpeed) * CalcSpeedScaleFactor(...)`
  (5365: conversion 45, divide 54, load 76, multiply 89), and the lane offsets are `LANE_WIDTH * (...)`. With both it
  is still 292.
- `CPickup::Update` (457410, 281): ObjectMessageAmount is `CurrentValue / 5.0f` (1075's vdiv), where this has
  `* 0.2f`, and the falling pickup's line is `-= CTimer::GetTimeStep() * 0.01f` (1195). With either or both it is
  still 281.

**Learned:** in these drafts, every subtraction, divide and compare already has the original's operand order. The
only operator that differs is 457410's `* 0.2f` against the original's `/ 5.0f`, which cl compiles to the same
masked code. Every other line where the columns give another order is a `*` or a `+`. cl sorts the operands of those by its own ranks (the
operand order section of docs/decompiling.md), so their source order is invisible to it unless the ranks tie, and they
didn't tie here. The brackets the columns back were round a whole right-hand side or round a product's operand, and
they changed nothing either. So on the drafts the check gives the original's text but not the original's bytes. fm3's
#2800 differed because the change there was in a sum with subtractions and a unary minus, where the order isn't
sorted.

**Next:** the claimed drafts (4629e0, 4c4570, 63e990, 6d85f0, 6e1a60) once they're free. For each, look at the
non-commutative lines first.
