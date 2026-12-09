# The line table's columns rebuild the statement an extra local stands in for

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a matched function keeps a local that the original's DWARF doesn't list, and without it the function
stops matching. The DWARF's locals and inlined calls look the same as the draft's.

**Seen:** `../gtasa-android/tools/lines.py --cols` on the original libGTASA.so gives each instruction's line and column.
Columns count a tab as one, so a statement at one tab's indent starts at column 2. In six of the extra locals of #2387
and #2397, the columns gave the original statement exactly, and that statement matched on PC with no extra local:

- `CClothesBuilder::RequestGeometry` (5a41c0): `AppendStringToKey` is called at ClothesBuilder.cpp:161:8, which is the
  callee's column after `\tkey = `. Writing `key = CKeyGen::AppendStringToKey(key, ".DFF");` and then passing `key` to
  FindItem matches. The local `fullKey` isn't needed.
- `CTaskInteriorGoToInfo::CreateFirstSubTask` (676640) and `CreateNextSubTask` (675890): `GetRadianAngleBetweenPoints`
  is on line 687 (653) and `LimitRadianAngle` on 688 (654), at column 13 (14), so there are two statements on the
  DWARF's one `heading`: `float heading = Get...(...); heading = CGeneral::LimitRadianAngle(heading);`.
- `CTrailer::PreRender` (6cfac0): at Trailer.cpp:453 PropRotate's store is at column 30, the subtraction at 43, and
  the MAX's compare and the product by the time step are on the same line. `fRotCarbAngle` is declared on line 450,
  where there is no code, ahead of the TWOPI test on 451. The only statement that fits those columns is
  `fRotCarbAngle = PropRotate = PropRotate - MAX(...) * CTimer::GetTimeStep();` with `fRotCarbAngle` as the angle
  argument. That is the frame slot the original pushes from.
- `CPlane::VehicleDamage` (6cc4b0): the DWARF lists one `GetDamageEntity` inline, on a line of its own (1598) ahead of
  `pVecDamagePos`'s, and one `GetIsTypePed` at the ped test, with no local. `pDamageEntity = GetDamageEntity();` reuses
  the parameter and matches.
- `CPopulation::TestSafeForRealObject` (6123a0) and `CWeaponInfo::GetWeaponReloadTime` (743d70) needed no columns: the
  DWARF does list a local, under another name and type (`CRepeatSector &rsector`; `int32 nMaxReloadSampleTime`, with
  one inlined getter per test on every other line, so an else-if chain).

**Try:** when a local isn't in the DWARF, look in the line table for another variable that takes the value: a
parameter, a local the DWARF lists, or a chained assignment. A store's column is the column of its `=`, and an
arithmetic operator's column is the operator's own. `-=` puts the store and the subtraction in one column, and
`x = x - y` puts them in two.
