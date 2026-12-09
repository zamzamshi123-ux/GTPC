# 2026-11-16: SinTabel/CosTabel in radians land, with the switch on fxEmitter.cpp's side (FAKEMATCH #2968) (dec6)

**Done:** fxEmitter.cpp's copies 4a1340/4a1360 (`CMaths::SinTabel`/`CosTabel` in radians) match. This follows dec4's
and dec5's notes (2026-11-16-2248, #2959; 2026-11-16-2311, #2963).

**How:** dec4 put Android's radians bodies in Maths.h and the table-unit body behind a switch for sprite2d.cpp. That
left CWaterLevel::CalculateWavesForCoordinate (6e6ef0) one C2 temporary short with the radians bodies (dec5). But
6e6ef0 already matches against the table-unit body, as main has it. So two of the three users (sprite2d.cpp and
WaterLevel.cpp) match against the table-unit body, and only fxEmitter.cpp needs radians. The switch goes the other way
round: Maths.h keeps the table-unit body by default, and fxEmitter.cpp defines `SINTABEL_RADIANS` before its includes
to get the radians bodies, with the cosine's product bracketed as libGTASA's columns show. Its callers pass radians, as
Android's do, so the unbacked `RADTOTABLE` goes. WaterLevel.cpp and sprite2d.cpp don't change. That makes one
FAKEMATCH, the switch, instead of the switch plus an invented temporary in 6e6ef0.

**DWARF checked for sprite2d.cpp:** libGTASA declares `SinTabel`/`CosTabel` at Maths.h:82/83 in all 203 CUs that have
them, sprite2d.cpp's included, and its DrawCircleAtNearClip inlines the same lines (88 and 93) with the same columns as
the other users. Android has one header revision, all radians, so it can't say why PC's units differ.

**Decided:** accepted with the switch tagged (#2968). The issue says what's proven: the kept COMDATs are radians,
727d60 and 6e6ef0 match only against table units. It also says what isn't: whether fxEmitter.obj was newer or the other
two were stale. WaterLevel.cpp's `* (SIN_TABLE_SIZE / TWOPI)` at each call isn't in Android's text and belongs to the
same question.

**Next:** #2968. A natural form of 6e6ef0 with the radians body (one IL temporary more or fewer ahead of the shading
line, dec5's notes) and a reason for sprite2d's table-unit angle would let one body serve all three.
