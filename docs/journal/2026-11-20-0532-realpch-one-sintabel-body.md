# 2026-11-20: realpch, one CMaths::SinTabel/CosTabel body (#2968)

**Done:** first step towards the original's real precompiled header (maintainer, 2026-11-20). Maths.h has one
SinTabel/CosTabel body, Android's radians one with the cosine's product bracketed as libGTASA's columns have it
(Maths.h:93), and fxEmitter.cpp no longer defines `SINTABEL_RADIANS`, which is gone. The two units built against other
bodies have them as file-local helpers, under #2968's tag:
- sprite2d.cpp's `SinTabelInTableUnits`/`CosTabelInTableUnits` (the table-unit body), for `DrawCircleAtNearClip`
  (727d60), which adds its step in table units;
- WaterLevel.cpp's `CosTabelUnbracketed` (the radians cosine without the brackets), for
  `CalculateWavesForCoordinate` (6e6ef0), whose calls are now Android's text (radians, no `* (SIN_TABLE_SIZE / TWOPI)`),
  as #3322 found; its sines are CMaths::SinTabel.

To let the helpers read the table, `CMaths::ms_SinTable` is public (tagged; Android's is private). Its decorated name
is `?ms_SinTable@CMaths@@2PAMA` now, so the five config rows naming `...@@0PAMA` are renamed.

**Learned:**
- With Maths.h precompiled (`GTASA_PCH_FILE` of Maths.h alone), fxEmitter.cpp, sprite2d.cpp and WaterLevel.cpp all
  match, so the body no longer depends on a define ahead of the includes: `__real@4222f983` stays in fxEmitter.obj.
- The change costs the count-fragile units nothing under the empty precompiled header (try-func on their 13 units).

**Decided:** the debt stays #2968's: which headers the original's sprite2d.obj and WaterLevel.obj saw is still
unknown, and the helpers say so. It's the same tag moved from a switch in a shared header into the two units, not a new
workaround, and it makes Maths.h precompilable.

**Next:** the stand-in classes of Game.cpp, Main.cpp, gamelogic.cpp, entryexits.cpp, Frontend_PC.cpp, PopCycle.cpp and
VisibilityPlugins.cpp.
