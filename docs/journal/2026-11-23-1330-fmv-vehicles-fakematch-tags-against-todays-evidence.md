# 2026-11-23: fmv, the FAKEMATCH tags of src/Game/Vehicles/ against today's evidence

**Job:** every open FAKEMATCH tag in src/Game/Vehicles/ (WaterLevel.cpp included) and #3403's three Vehicles items:
the original's natural form with evidence (rows, columns, DWARF locals and inlined call lines, cast DIEs, inline
copies, Android's text, the bytes), landed only where it keeps the bytes and removes the tag without adding another
invented form.

## Notes as I go

- *#1162, CVehicle::SpecialEntityCalcCollisionSteps (6d0e90).* libGTASA's DWARF has `CPhysical::GetMatrix` inlined
  once, at 1137 (the forward test), and none at 1138/1139: its only instruction is the `m_pMat` load 1137 already
  made (fmp's missing-record symptom). So the right and up tests can't be told from `m_pMat->` and a GetMatrix() form
  at 1137 would be backed. Under cl 13 every mix fails (whole-file try-func on 2ce0a7146, GetMatrix() at 1137 only:
  8 bytes at +fd; at 1138 only: 4 at +fd; 1139 only: 4 at +185; all other mixes 8 at +fd). GetMatrix() returns a
  reference where `m_pMat` is a pointer, and cl reloads the forward vector's x through it in the other order. Tag
  stays.
- *#3403, MarkQuadsAndPolysToBeRendered (6e5810), the `==` order.* r15c (line-diff.py `--keep`, the whole unit both
  ways) gives our `bInInterior == bWaterInInterior` and Android's `bWaterInInterior == bInInterior` the same object:
  code, line table and DWARF byte for byte once the paths are masked. The compare's row (836:9 etc.) is the
  condition's start either way, and neither operand leaves a conversion row. cl 13 needs ours (Android's: 4 bytes from
  +6a). A (U) note, no tag.
- *#3403, AddSingleWheelParticles (6de880), BIKE/QUADBIKE.* QUADBIKE first is 2 bytes off at each of the three sites
  alone (+999, +704, +4ce): cl 13 emits an `||` of two equality tests in written order, and PC compares BIKE (9)
  first everywhere. libGTASA's columns give mobile's order, PC's code excludes it: an (RV) note.
- *#3403, ProcessWheelRotation (6d1230).* epi4's switch with WheelPitchIncrement landed in #3582 (afx); line-diff has
  0 hunks of ours. Done.
- *#3324, train.cpp IsNextStationAllowed (6f7260) and SkipToNextAllowedStation (6f72f0): LANDED.* The tag tried
  eLevelName with our operand order. The columns tell the order: 3097's `vcvt` of Level is at :6 (the condition's
  first operand, an implicit conversion sits where the converted expression starts), GetStatValue at :15 (6 + `Level
  <= `), the `<=` at :12; 3129 the same at :7/:16. `eLevelName Level = ...; if (Level <= CStats::GetStatValue(...) +
  1.0f)` matches both under cl 13, and line-diff leaves only a tab/space offset on the line.
- *#3818, FindNearestWaterAndItsFlow (6e9d70): LANDED as a (U) form.* libGTASA's early return merges the two camera
  stores into one `strd` at 4293:29 (DistanceToWater's `=`), so HeightOfNearestWater's line has no row of its own.
  The rows' form (`DistanceToWater = 0.0f; HeightOfNearestWater = 0.0f;`) is 4 bytes off at +2e1 under cl 13 (the
  quad loop's x87 order), and so is Height first (a TheCamera relocation moves). `TheCamera.DistanceToWater = 0.0f;
  TheCamera.HeightOfNearestWater = TheCamera.DistanceToWater;` matches, and r15c (line-diff `--keep`, both texts)
  gives it and the rows' form the same object byte for byte: clang forwards the load from the store and merges the
  stores. What cl needed is one 0.0f literal, not the chain. Semantically odd (a height set from a distance), but
  libGTASA can't tell it from the rows' form.
- *#3818, SetUpWaterFog (6ea...), case3/case1/case2.* No new lead: the three tests' compares are folded into the
  sum's selects and clang reassociates the integer adds, so 5193's `+` columns (14, 22) don't fix a written order.
- *#1640, ProcessSwingingDoor (6a9d70), orien.* libGTASA's 6811 has one row at the declared name's column (:10) for
  the three element stores (`strd r5, r5` + `str r5`): an aggregate initialiser (0230's symptom), Android's
  `{0.0f, 0.0f, 0.0f}`. Under cl 13 that is 4 bytes off at +2d1 (the tag's DotProduct load order); `{0.0f}` and `{0}`
  zero the array another way (10 functions of the file move). Tag stays.
- *#2396, CDoor::Process (6f4040), fAngle.* PC's code is `fld m_fAngVel; fadd m_fAngle; fst m_fAngle`, then the byte
  store of m_nDoorState and the four compares against the value still on the x87 stack. cl 13 doesn't forward a
  member store to a later load of the member, so only a local keeps it there, and the DWARF has none. No new lead.
