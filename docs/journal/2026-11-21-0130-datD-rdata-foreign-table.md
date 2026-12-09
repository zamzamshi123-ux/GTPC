# 2026-11-21: datD, three files' `.rdata`, font.cpp's `foreign_table` and CollisionPlugin.cpp's EH table placed (#2746)

**Done:** five sections are the original's and placed, with no header symbol added:

| file | range | how |
|-|-|-|
| TaskCollisionResponse.cpp | `.rdata` 86f10c-86f168 | bytes were the original's; HitHurtsPed's vertical test takes the number |
| Bmx.cpp | `.rdata` 8714b0-871528 | Android's TweakFloats as one block in Android's order; BILLS_EXTENSION_LIMIT and `1.0f` as PC reads them |
| TaskGoTo.cpp | `.rdata` 86fc68-86fd18 | `g_VehicleAtRestSqr` first; GoToPointAnyMeans's `ms_fTargetRadius` dynamically initialised |
| font.cpp | `.data` 8d5bd8-8d5cd8 | Android's `foreign_table`, PC's entry 0x30 0 |
| CollisionPlugin.cpp | `.rdata` 88e334 | ClumpCollisionStreamRead's EH table |

Rows, labels and asm cuts are by hand, as data-rows.py writes them (the tool wrapper doesn't run it).

**What the constants' readers show.** An alias that sends a file's own constant somewhere else is a source form PC
doesn't have:
- TaskCollisionResponse.cpp: `ms_fMinVertDamageImpulse` was aliased to `__real@40400000` (858b3c). The original has the
  member at 86f12c, which nothing reads, so HitHurtsPed's test had the number (or a macro of it) where Android names
  the member. With `3.0f` the section is the original's whole.
- Bmx.cpp: the 1.0f at 8714bc sits where Automobile.h's `BILLS_EXTENSION_LIMIT` comes in the include order, and the
  wheel-line tests (Android's Bmx.cpp:903/910, which name it) read it there. The freewheel tests read the pooled
  `__real@3f800000`, as the file's other freewheel tests already wrote `1.0f`. The invented `BMX_BILLS_EXTENSION_LIMIT`
  is gone.
- TaskGoTo.cpp: `fTargetRadiusCopy` (c18db4, "a copy nothing reads") is CTaskComplexGoToPointAnyMeans's
  `ms_fTargetRadius`: TaskCar.cpp and script8.cpp read it there. It's set from `CTaskSimpleGoTo::ms_fTargetRadius` by its
  own initialiser (852860), so the `.rdata` has no 0.5f for it. The `.bss` (placed) is unchanged; the initialiser's key
  is the member's now.
- font.cpp: data-map's `count` for 8d5bd8 was a table its own code reads through `foreign_table[a - 128]` (the
  relocation is 0x100 before the table, so the readers' pass missed it).

**Left (released on #2746):**
- Automobile.cpp and Bike.cpp: their own constants are Android's definition order, but the original has
  `GAME_AIR_RESISTANCE_MASS` (1000.0f) ahead of Automobile.h's `BILLS_EXTENSION_LIMIT`, i.e. in handlingMgr.h as Android
  has it (handlingMgr.h:13), which every handlingMgr.h reader pays for. Automobile's also has Android's
  `TOWTRUCK_OFFSET_Z` (1.0f) between `TOWTRUCK_OFFSET_Y` and `TRACTOR_OFFSET_Y`.
- Planes.cpp: NO_PLANE_ZONE's twelve values are `__real@` constants in the original (871a78-871aac; fluff.cpp shares two),
  Android's literals. As literals, AreWeInNoBigPlaneZone (FAKEMATCH #3464) squares y before x in its first test (the
  `__real` symbols number differently from the statics), so the named statics stay.
- Ped.cpp: the original emits `PED_SLOPE_PITCH_RATE_SLOW` (86c27c), which nothing reads, and has
  `BIKE_RIDING_SKILL_LIMIT` last (86c2a4, Android's line 3393, after its reader).
- d3d9raster.c and d3d9vertexshaderutils.c: not attempted.
