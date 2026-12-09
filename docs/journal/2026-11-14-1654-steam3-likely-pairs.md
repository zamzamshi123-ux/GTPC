# 2026-11-14: steam3, Steam's build as a witness for the likely pairs and the rest of the table

**Done**
- 430050 `CCarCtrl::GenerateOneRandomCar`: the Density selection as `MIN(From, To)` (libGTASA's row 1049 is one column,
  a macro's), SetCoors.z's last product `To.z * Fraction` (columns exact), and the eight link-direction products through
  pathfind.h's `UNK_MACRO_422760(...) * Invert`, as the rest of carctrl.cpp. cl 13 stays at 9 masked; brackets round
  both SetCoors.z products and round `Max(...) * GenerationDistMultiplier` take it to 7, but libGTASA's columns show no
  brackets there, so they're not kept. The Density loads follow cl 13's operand order (`To > From ? From : To` gives the
  loads and the default store but `cmp al, cl; ja`).
- The six `likely` pairs all hold up (same calls, same shape, instruction counts within a few): 72cae0 ScanWorld 25 -> 4
  masked, 5f1fa0 29 -> 23, 6d85f0 FlyingControl 405 -> 377 (the Dodo's angles of attack as one expression each),
  4165b0 TestSphereTriangle cl 13 unchanged but VC10 53 -> 23 (fDistanceToPlane squared as a product), 5f5a30 and
  6a8c00 notes only (Steam's operand orders and the re-release's 1.05 expression).
- From the certain list: 604500 ScanForCollisionEvents 275 -> 226 with the tests both exes have; 436540
  UpdateCarOnRails: VC10 is now Steam's code exactly (since solo60's casts), so the text is the re-release's and cl 13's
  13 are numbering; notes on 557530 (Steam's CVector operators) and 41da30 (GetPosition pointer slots only, no lead).
  68dc60 and 4cc970: nothing beyond the notes already there.

**Learned**
- dual.py runs on `likely` pairs as well as `certain` ones; check the pair by its calls and instruction count first.
- Where libGTASA's rows and Steam disagree, the two PC exes agreed with Steam each time (symptom 2026-11-14-1654).
- VC10 reuses dead parameter homes for spills: in FlyingControl it picks [ebp+0Ch] and [ebp+10h] the other way round
  from Steam, which counts against an otherwise identical structure.

**Next**
- 604500: what dead store 1.0 kept (ebx = &m_vecMoveSpeed into cornerAngle's slot) that cl 13 can't prove dead.
- 72cae0: the i == iHighestY arm's Floor(leftValue - leftDelta) tail merge (the right side's twin merges as 1.0 does).
- 430050: the Density loads' operand order and the two scheduling spots.
