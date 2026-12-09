# Sector and angle conversions whose rows sit at one column are Android's macros

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: order

**Symptom:** libGTASA has every row of `int32 nLeft = CMaths::Floor(rect.left / 50.0f + 60.0f);` (the member load, the
divide, the add and the conversion) at the column where the right-hand side starts, and every row of `x * 180.0f / PI`
or `x * PI / 180.0f` (and of an argument such as `-fDotP` inside it) at one column. Written out, the divide and the add,
or the multiply and the divide, would each sit at its own operator's column.

**Try:** write the line through the macro whose expansion starts there. Android has a name for each: `SECTOR_FROM_COORD`
(its Entity.cpp; it includes the `CMaths::Floor`, which is why the load is at the right-hand side's start and not at the
argument), `RADTODEG(x) ((x) * 180.0f / PI)` and `DEGTORAD(x) ((x) * PI / 180.0f)`; `WORLD_TO_LOD_SECTOR` (#2596's,
no Android name) for `x / 200.0f + 15.0f`, and Android's `SCREEN_SCALE_X` in PostEffects.cpp's PC operand order for
`10.0f * (RsGlobal.screenWidth / 640.0f)`. 164 lines in 45 matched functions of 17 units now go through them and all
still match. The macros' brackets are natural sources of the brackets two FAKEMATCH (#1766) sites needed:
CEntity::LivesInThisNonOverlapSector's midpoints (SECTOR_FROM_COORD brackets its argument) and DoBulletImpact's two
fAngleOfIncidence lines (RADTODEG's outer brackets). A clamp written `MAX(...)`/`MIN(...)` puts the whole line at MAX's
column, so it says nothing about a macro inside it.
