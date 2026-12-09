# A statement's code sits ahead of a run of ABS tests

Family: order

**Symptom:** the original does a small computation (here `fld [MainVec.x]; fchs; fstp [MainVecPerp.y]`) just before a
run of `ABS(...)` sums, each of them a `fcom; fnstsw; test ah, 5; jp; fchs` with its own little block, where ours has it
after the whole run. With every block after the first `jp` laid out differently, the stores that follow (the corners'
member copies) fall into other places as well, so the diff looks like scheduling all through the tail of the function.

**Try:** write the statement ahead of the ABS sums in the source. cl doesn't move it across the blocks the `jp`s make, so
the source order is what places it. In `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0, #238),
`MainVecPerp = CVector(MainVec.y, -MainVec.x, 0.0f);` moved from after Android's `OffsetLength = ABS(...) + ABS(...);
OffsetWidth = ...;` to before them took the draft from 409 to 181 bytes, and every corner store came out in the
original's place.
