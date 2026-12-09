# A matrix's translation read through its members numbers them where GetTranslate() doesn't, and the columns tell the two apart

Family: order

**Symptom:** a function that adds `OurMat.GetTranslate()` to two boxes (`BoxMinTrans += OurMat.GetTranslate();`) is
off in the sums' operand order, and only reading `OurMat.tx`, `ty` and `tz` early (a dead `if (bDebug)` block, folded
away with no code) fixes it: cl 13 numbers a member's split variable at its first reference, and a CVector reference
returned by GetTranslate() doesn't reference the members. `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0) was
matched that way (FAKEMATCH #2751).

**Try:** look for the original's own member reads in libGTASA's columns. `GetTranslate().` is 14 characters, so each
statement written `OurMat.tx += ...` in the original has its `+=` and everything after 14 columns earlier than
Android's `OurMat.GetTranslate().x += ...`: 4619c0's 947/948 (14, 17, 46, 52), 954's `OurMat.tz -= BoundBoxMin.z`
(15, 30), 801's `+=` (15) and 950's `OurMat.tz =` (14) fit the member form exactly, and the objects are placed with
CPlaceable's three-float SetPosition (libGTASA inlines `SetPosition(float, float, float)` at 782 and 968, two rows 22
columns apart, as `OurMat.tx, OurMat.ty, OurMat.tz` puts them). Written that way the function matches with the dead
block gone; none of the four box sums changed. Measured on 4619c0 with the block removed: the barriers' `OurMat.tx +=`
/ `OurMat.ty +=` with the ground test's member arguments alone match; the `OurMat.tz` lines alone are 514 bytes off,
as the block removed is; SetPosition's three floats alone are 3089 off. So it's tx's and ty's own reads that number
them, even though those statements come after the car loop's boxes. r4d, 2026-11-25.
