# 2026-11-16: libGTASA's location lists over the game drafts (asm21)

**Done:** read every free game draft's locals against libGTASA's DWARF: each local's location list with its ranges'
first and last instructions mapped to line and column (a dump script over `llvm-dwarfdump --lookup` and
`llvm-symbolizer`), each range's defining statement paired with ours through `line-diff.py -v`, the DWARF's locals
missing from our text, and each local's scope (function level or a lexical block) against our declaration's depth.
Location lists read for 40c6b0, 4629e0, 4c4570, 4c8e60, 5d9900, 5dad00, 5f1fa0, 60dc50, 629920, 63e990, 6513a0,
6e1a60, 70a960, 714650 and 738b20, and the scopes for those and 42de80, 457410 and 6d85f0 (not taken: those with live
claims, the audio units, CamControl, and the PC-only 45d060, 4caae0, 745920 and PrintMap, which have no mobile body to
read; 457410's mobile body differs too much for its rows to pair).

One draft changes: `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0) goes from 293 masked instructions to 116.
libGTASA's only fCurrentHeading is a local of the heading blend's block, as Android's text has it, where ours was
declared at function level and reused in the GETOUT block; and the original's GETOUT stores the heading into a frame
variable, so it's assigned to one of the DWARF's unused function-level floats (fTimeStep here; fCurrTime gives the same
bytes), with Android's `float fTotalTime, fCurrTime;` and `float fTimeleft, fBlendDelta, fTimeStep;`.

Measured and not kept (no change in the masked count): `bool fail, rt;` in 40c6b0 (the DWARF's and Android's `fail`,
const 0); pFrame assigned once ahead of 4c8e60's three arms, as Android has it and the DWARF's range for it (from the
nameAssoc load at 1333:17, ahead of the arm tests) shows, 40 -> 66; `CGeneral::SetRandomSeed` for 5dad00's `srand`
(libGTASA inlines SetRandomSeed at 287), 79 either way.

**Learned:** symptom 2026-11-16-0607 (a local's DWARF scope decides which slot group it joins). Everywhere else the
location lists agree with our text: each value goes to the local we assign it to, and the ranges that start elsewhere
are spill slots, block joins or clang's own CSE (6e1a60's lightFxId1 is lightFxId2's register plus 4).

**Next:** 6513a0's frame still wants fXBlend one reference more (frame-model.py `whatif`), which no instruction of the
original shows; and which unused float the GETOUT heading went into is open.
