# A lerp whose operators share one column is a macro whose brackets a tag stood for

Family: floats

**Symptom:** a matched function needs a bracket round one argument or right-hand side that changes nothing in C++
(FAKEMATCH, #1766's kind), and libGTASA's rows put every float operation of that expression (the subtraction, the
multiply and the add of a lerp, or a random fraction's modulo, multiplies and add) at one column, the argument's or the
right-hand side's first, where a written-out expression has a row at each operator. A scan of every tagged function's
rows for lines whose two or more `vadd`/`vsub`/`vmul`/`vdiv` sit at one column (`lines.py --cols`, files under `.h`
left out) finds them.

**Try:** the expression as a function-like macro, fully bracketed, with a placeholder name: its own brackets are the
bracket cl 13 needs. Four tags went this way (fm1): `CCam::Process_DW_PlaneCam2` (51cc30, `fwd *= (1.0f - 2.0f *
(t))`, Camera.cpp:18674's multiply by -2 and add of 1 at column 10), `CCam::Process_DW_HeliChaseCam` (51a740, the source
lerp `((a) + ((b) - (a)) * (t))` for all three components, 17760:17 and 17762:6, where only x had been bracketed),
`CCam::Process_DW_BirdyCam` (51b850, the sine-eased lerp for all three, 18247:18 and 18248:7) and
`CVehicle::AddSingleWheelParticles` (6de880, vel.z's `(((rand() % 10000) * 0.0001f) * ((hi) - (lo)) + (lo))`,
Vehicle.cpp:6994:15). A macro adds no symbols, so the count-fragile 51a740 kept matching. The same scan's other hits in
those functions were already written out and matching, and it found nothing for the other bracket tags; the brackets of
`Process_Editor`'s Beta step (50f3f0) aren't a macro's (the rows have the constant ahead of XValues at their own
columns, and only `(DEGTORAD(1.5f) * XValues) / 19.0f` also matches, a bracket still).

**The same two macros in matching code (lds16, #3885).** The macros fit untagged code too, and changed nothing in the
bytes there. lds16 wrote the sine-eased lerp as `UNK_MACRO_51B850` in the eased branches of
`CCamera::ProcessVectorTrackLinear(float)` (50d350) and `ProcessVectorMoveLinear(float)` (50d430), with rows
16929/16930:27 and 16950/16951:26, one column at the right-hand side's start. It did the same for both angles of
`CIdleCam::ProcessSlerp` (5179e0, rows 2969:11 and 2970:11) and for `Process_DW_HeliChaseCam`'s zoom ease (51a740,
`UNK_MACRO_51B850(pS->zoomFOVStart, pS->zoomFOVEnd, t * (1.0f / pS->zoomInTime))`, Camera.cpp:8017, row 17783:12
with the divide). The linear branches of the first two take `UNK_MACRO_51A740` (rows 16935/16936:27 and
16956/16957:26), and its `#define` moved up beside 51B850's (Camera.cpp:136 and :146, each with its rows in the
comment). The z lines have no rows of their own, as clang merged their code with the other branch's. Same bytes in all
of them, and cwprobe kept Camera's window, since a macro adds no symbols.

`CIdleCam::ProcessFOVZoom` (517bf0) stays a lead. Both of its eases are merged into one tail at line 0. The tail's
row is 0:18, and 18 is the column of the row before it (3099:18, the `strb` at 3d3fca). The `vdiv` that works out `t`
(3d3fe8) is in the same 0:18 run as the ease's operations, wherever its division was written. So a line-0 tail's column
isn't evidence for any one line
([11-14-0243](2026-11-14-0243-a-line-0-row-on-plain-code-is-two-copies-clang-hoisted-or-merged.md)). Only Android's
and ProcessSlerp's forms suggest the macro there.

The product in `UNK_MACRO_51A740` changed after this: rsw10 (#3917) wrote it `(a) + (t) * ((b) - (a))`, because only
that order lets the z lines' tails merge as libGTASA's do. mbo (#3922) found 51B850's outer order pinned the same way.
How the rows show a one-column macro's order is in
[11-23-1012](2026-11-23-1012-a-one-column-macros-operand-order-shows-only-in-which-lines-keep-rows-and-a-ternary-macros-arm-order-in-its-conditional-moves-condition-code.md).
