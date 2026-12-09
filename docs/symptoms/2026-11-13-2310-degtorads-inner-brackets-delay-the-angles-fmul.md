# DEGTORAD's inner brackets delay the angle's fmul behind integer work

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: floats

**Symptom:** a `fld angle; fmul [PI / 180]` issues the fmul right after the fld, where the original issues one or two
integer instructions between them (in `CRadar::DrawEntityBlip`, 587000, `movsx eax, bp; mov [esp + 28h], eax` for
the `fild` of `offset_pos` that comes next), and a push or `fld st(1)` later in the block follows that. The sched log
shows the fmul ready one cycle after the fld.

**Try:** write the conversion with `DEGTORAD(x)`, `((x) * PI / 180.0f)` (Android's macro; Maths.h's since #3908, so
don't define it in the file), instead of `x * PI / 180.0f`. Its inner `(x)` round the member read is a `#615` node
between the fld and the fmul, which then becomes ready three cycles later, after the integer instructions. Bracketing
the whole product, the `Cos`/`Sin` call or the operand on only one of the two lines doesn't do it. Matched 587000
(with DEGTORAD at all four runway angles). Same mechanism as the bracketed `(float)` cast of symptom 2026-11-13-2221.
