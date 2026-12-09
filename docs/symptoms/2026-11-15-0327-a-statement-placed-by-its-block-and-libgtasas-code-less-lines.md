# A constant store is placed by its block, and libGTASA's code-less lines say where the block can be

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: flow

**Symptom:** a constant assignment (`ReturnVal = 1.0f;`, a clamp's `fForce = 0.2f;`) that Android writes at a
declaration or inside an `else if` lands one block early or with the wrong compare sense, and the tag moved it to a
line that libGTASA's rows rule out. Seen in `CCarCtrl::TestCollisionBetween2MovingRects` (425b30) and `CWeapon::Fire`
(742300).

**Try:** the exact scheduler (#2528) only orders nodes inside a block, so a statement's source position matters only
through WHICH block it lands in (and ties). Find the block the original's instruction is in, then look for lines in
libGTASA's table that have no rows (`tools/line-diff.py <src> <addr> -v`; gaps between consecutive rows, or
`llvm-dwarfdump --debug-line` of the range): a constant store kept in a register has no row on ARM either, so it sits in
such a gap. 425b30's `fld 1.0` is in the block after the last GetPosition branch; libGTASA has no rows from the bounding
boxes' lines (3692) to the loop (3711), and `ReturnVal = 1.0f;` just ahead of the loop matches (anywhere from
HisBBHalfLengthPos on does, at the declaration it's loaded ahead of the prologue). Also: cl threads a constant just
stored past a following test of the same variable, so two plain ifs (`if (f < 0.2f) f = 0.2f; if (f > 1.0f) f = 1.0f;`)
give exactly the `else if`'s code with the `<` compare (`test ah, 5; jp`) - 742300's rows 381 and 382 have the same two
columns each, as two one-line ifs give and a MAX doesn't.
