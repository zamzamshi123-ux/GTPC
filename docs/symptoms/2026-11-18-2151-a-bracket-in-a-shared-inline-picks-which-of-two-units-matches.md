# A bracket in a shared inline picks which of two units matches

Family: calls

**Symptom:** two units inline the same header function, and its body has an optional pair of brackets round a product.
Each unit matches with one choice and not the other. Here it's `CMaths::CosTabel` in radians: with
`(Int32)((Arg * SIN_TABLE_SIZE / TWOPI) + SIN_TABLE_SIZE / 4)`, `RotateVecAboutVec` (4a1780, fxEmitter.cpp) matches and
`CWaterLevel::CalculateWavesForCoordinate` (6e6ef0) is 7 bytes off (the shading DotProduct's factored sum comes out
`x + y + z` where the original has `z + y + x`). With Android's unbracketed
`(Int32)(Arg * SIN_TABLE_SIZE / TWOPI + SIN_TABLE_SIZE / 4)`, 6e6ef0 matches with Android's own text (radians at every
call, no `* (SIN_TABLE_SIZE / TWOPI)`, `MAX` as now) and 4a1780 is 13 bytes off (`t * axis->x * axis->y` as
`fld [y]; fmul [x]; fmul st(1)` against the original's `fld st(0); fmul [x]; fmul [y]`). The out-of-line copies
4a1340/4a1360 match either way.

**Try:** nothing made one body serve both (#2968). Not changing the flip: the quarter turn first
(`SIN_TABLE_SIZE / 4 + Arg * ...`), an `Int32 Index` local in the body (bracketed or not), a doubly bracketed sine, in
4a1780 the cross terms declared first or `c, s, t` declared at the top; worse: the sine before the cosine (148 bytes),
the axis components in locals (184), Android's `(UInt8)(UInt32)` casts (417 in 6e6ef0), `CMaths::Max` (116), and with
the bracketed body DotProduct's operands swapped in 6e6ef0 (the same 7). So when a header inline's brackets look
invented, check every unit that inlines it: two units may each need a different one, as if built against different
revisions of the header.
