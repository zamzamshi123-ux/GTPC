# 2026-11-20: pchbss, what a real precompiled header does to `.bss` first-touch order (#2746, #3382)

**Done:** measured, not changed. The build keeps its empty precompiled header. What's new:
- `build.py`: `GTASA_PCH_FILE=<header>` precompiles that file's text instead of the empty header, for every tool that
  compiles through build.py (try-func.py, count-windows.py, bss-order.py, ...). Its `#include "..."` lines are found
  from src/, and the headers they reach are in the cache keys. An experiment's header gets a name of its own in
  build/pch, so it can't clash with the empty one. Without the variable, the keys and the objects are what they were.
- `bss-order.py` precompiles build.py's header text (it wrote its own empty one), with the include folders.
- docs/symptoms/2026-11-20-0421-* and docs/decompiling.md#a-real-precompiled-header have the results.

**Learned** (on a2538e82d):
- The experiment, (a) a header included normally under the empty precompiled header and (b) the same header inside the
  precompiled header: (a) gives d, b, a, c and (b) gives d, c, b, a for `struct S {static int a, b, c, d; static int gc()
  { return c; }}; int S::a, S::b, S::c, S::d;`. A touch made while `/Yc` builds the header doesn't count in the unit,
  even when the unit calls that inline before the definitions. In-class bodies are parsed at the class's end in both
  cases, called or not.
- With the right headers precompiled, every #3382 file's `.bss` is its definitions reversed, with nothing pinned:
  streaming.cpp, AnimManager.cpp, and Clock.cpp, which comes out wholly in the original's order with no source change.
- A precompiled header's dynamically initialised constant is in a unit's `.bss` only if the unit reads it. The
  original has Camera.h's and handlingMgr.h's in every unit that includes Camera.h (285). So neither was precompiled,
  nor anything including Camera.h (BaseModelInfo.h, ModelInfo.h, VehicleModelInfo.h).
- The original's order says 19 headers were precompiled (in the symptom). Every list built from them breaks something:
  - fxEmitter.cpp's SinTabel switch (#2968), for any header that reaches Maths.h;
  - seven files' stand-in classes;
  - windows.h clashes, from GenericGameStorage.h and FileMgr.h;
  - TexturePool.cpp's `_RwD3DDevice`, once rwcore.h is precompiled;
  - the count-fragile functions: 7 broken with Streaming.h alone, 4 with AnimManager.h too, 15 with Timer.h, Clock.h,
    Draw.h and shopping.h too. 5f8180 has no window at all in -16..+15 with Streaming.h.

**Decided:** no precompiled header lands. A single list would only work after #2968 has one body, the stand-ins are
replaced by real includes, and every fragile unit has been re-paid with backed declarations for that list's shift.
Each of those is a pull request of its own, and the maintainer chooses which list to aim at.

**Next:** in that order: #2968, the stand-ins (no byte change), and then the re-pay for the chosen list. Measure it
with `GTASA_PCH_FILE` and `count-windows.py`. Then reorder each #3382 file's definitions, run `data-rows.py bss`, and
put the bodies back.
