# A clamp with no line of its own is a macro on its declaration's line

Family: floats

**Symptom:** a matched function clamps a value in an `if`/`else` or a `?:` statement of its own, and libGTASA's line
table has no line for it: the declaration's line is followed straight by the line that uses it, and the declaration's
divide (or the sum being clamped) sits at its right-hand side's first column, where written out the operator would
have a row of its own (`lines.py --cols`). Or a min/max pair shows a `vmin` and a `vmax` with the sum's operations at
the first column of two consecutive lines.

**Try:** the clamp as a macro on that line: `CLAMP(x, 0.0f, 1.0f)` on the declaration, or `MIN` then `MAX` as two
assignments. cl 13 gave the same bytes in `CCam::Process_DW_CamManCam` (51b120, 18039:13, 18046:19) and
`Process_DW_PlaneSpotterCam` (51c250, 18381:14, 18388:20), whose FOV eases are the eased-lerp macro too (18040:17,
18047:12; 18382:12, 18389:13; `ProcessFOVLerp`, 16968:13). In `FxEmitterBP_c::Render` (4a2c40, fxEmitter.cpp:701-706)
`MIN(1.0f, x)` and `MAX(0.0f, m)` match the original, which tests `1.0 < x` first. Android's argument order,
`MIN(x, 1.0f)`, doesn't match, so the bytes choose the operand order the columns can't show.
