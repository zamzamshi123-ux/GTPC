# 2026-11-21: dat13, Planes.cpp's literals, script7.cpp's numeric_limits, fx/RealTimeShadow/TexturePool's .data and AEVehicleAudioEntity.cpp's .bss (#2746)

**Done:**
- **Planes.cpp:** the twelve no-plane-zone constants were file-scope `static const float`s with invented names, so
  they were in the file's own `.rdata` (8718f4), which the original's isn't: it ends at 871944. The original has them
  as `__real@` constants among the file's COMDATs (871a78-871ab0). AreWeInNoPlaneZone and AreWeInNoBigPlaneZone now
  use Android's literals, and each function's come out last used first, the exe's order. With literals Android's own
  form of AreWeInNoBigPlaneZone (`(TestCoors - CVector(...)).Magnitude2D() < 800.0f`) gives the original's bytes, so
  its `FAKEMATCH (#3464)` tag goes: with the named constants it had been 103 bytes off. The `CVector2D(...).Magnitude()`
  form gives other x87 stack order with literals. fluff.cpp's rows for 2200.0f and 1300.0f (871a88, 871a8c) move to
  Planes.cpp, whose they are by place. The own `.rdata` (8718f4-871948) is then the original's and is placed too.
- **script7.cpp:** 859f90-85a0c4 is VC7's `<limits>`: including it makes every `numeric_limits` specialisation's and
  `_Num_base`/`_Num_int_base`/`_Num_float_base`'s static constants as COMDATs (98 of them), whether read or not, and
  script7.cpp's object is the first in link order with them. `#include <limits>` goes ahead of its game headers so they
  come after its `.rdata`. data-rows.py placed the runs it could tell apart; the rest (1-byte bools whose bytes are
  found many times) were laid out by hand in object order at each section's alignment, every byte checked against the
  exe (0 differ), ending exactly at script8.cpp's 85a0c4. What the original included that brought `<limits>` in isn't
  known.
- **fx.cpp:** 8a6220 is Android's `g_windDir = {1, 0, 0}` and `g_windStrength = 1.0f` (fx.cpp:20-21), which nothing on
  PC reads.
- **RealTimeShadow.cpp:** 8d5208-8d5218 (1, 130.0f, 0.8f, 1) is the file's `.data`; nothing reads it and Android has
  nothing there, so the four are named from their place (#3299).
- **TexturePool.cpp:** 8d6085 is a second byte of 1 after `gbD3DPoolsEnabled`, named from its place. The row's size
  goes from 1 to 4 by hand, as the section grew at its end.
- **AEVehicleAudioEntity.cpp:** its `.bss` (b6b98c-b6bac0) is the original's: `s_DummyEngineSlots[10]` is defined
  (Android's 489) ahead of PC's other statics, which come out last defined first; `AE_RAIN_ON_CAR_OFFSET` moves to the
  DWARF's place (5689, before the jets' 7830) with a zero float on each side that nothing reads (b6b9e8, b6b9f0, named
  from their place), and `AE_RC_AIRCRAFT_MAX_VOL` after `AE_TRAIN_ENGINE_MIN_VOLUME` (DWARF 9651 after 9190). The
  `= 0.0f` statics come out in definition order, as before.

Nine asm files are gone. data-coverage.py on a03c3a4b8 and after: `.rdata` 0xc9e bytes in 34 files to 0xaee in 29
(0x1b0), `.data` 0x3d1 in 19 to 0x3ae in 16 (0x23), `.bss` 0x404 in 9 to 0x2d0 in 8 (0x134).

**Not done:** item 3 of the brief (GAME_AIR_RESISTANCE_MASS into handlingMgr.h, Camera.cpp's `.rdata`): both are
count-fragile and need sweeps across the eleven units that read handlingMgr.h; Automobile.cpp's own `.rdata` shows
the original has the constant right after handlingMgr.h's 50.0f there too (870fcc), as in Planes.cpp.
