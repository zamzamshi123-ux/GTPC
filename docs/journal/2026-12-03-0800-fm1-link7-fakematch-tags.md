# 2026-12-03: three FAKEMATCH tags from #4475's copy order, reviewed (#4823, #4825, #4829, fm1)

**#4823, Timer.h's `(uint32)` cast: backed, tag removed.** libGTASA's rows for GetTimeElapsedInMilliseconds' inlined
instances (CGangWars::Update, three of them, all Timer.h:83) put the `vcvt.u32.f32` at column 65, the `vmul` (and
its 1000.0f) at 74, the `ms_fTimeStep` load at 77 and the `vdiv` at 90. A scratch compile with the NDK's clang
(`tools/cc.sh`, `-g`) shows where clang puts a conversion: at its operand's first column, for an implicit conversion
and for an explicit cast alike (`return (uint32)(a / b * c);` reports the bracket after the cast). So the converted
value is a bracketed `(1000.0f * (ms_fTimeStep / 50.0f))` (65: `(`, 74: `*`, 76: `(`, 77: the member, 90: `/`), and
it starts 9 columns after `return ` would end, where GetTimeInMilliseconds' member (:76) starts 1 after: room for
`(uint32) `. A bracket around the whole return value has no other reason. GetTimeElapsedInMillisecondsNonClipped (:87,
CTheScripts::Process) has the same shape 10 columns on (75, 84, 87, 110), the length its name adds. Android's text has
no cast; ours keeps its operand order (form only, bytes unchanged).

**#4825, streaming.cpp's Placeable.h line: readable, unbacked, stays tagged; closed as accepted.** I tried Android's
own lines that come ahead of Camera.h and have no copy in the run (IplStore.h, ColStore.h, pathfind.h, record.h, in
its order; and pathfind.h alone) in place of Placeable.h: the stub still comes ahead of math.h's fabsf/floorf/sqrtf
(406c90-406cc0), 16 functions out of place. CutsceneMgr.h and script.h have copies later in the run, AnimManager.h is
precompiled. sh2's checks (#4475) cover the rest.

**#4829, IplStore.cpp's Pad.h line: readable, unbacked, stays tagged; closed as accepted.** lk1 tried all 21 of
Android's include lines and about 10 more. libGTASA's IplStore.cpp line table lists no Pad.h among its files (it has
Placeable.h, Maths.h, ModelInfo.h, the ColModel headers, ...), so nothing points at Pad.h either.
