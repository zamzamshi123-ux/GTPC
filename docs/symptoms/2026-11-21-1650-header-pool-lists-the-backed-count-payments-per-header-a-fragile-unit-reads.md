# header-pool.py lists the backed count payments per header a fragile unit reads

Family: tools

**Symptom:** a header or data change moves a [count-fragile function](../decompiling.md#count-fragile-functions) out of
its window, and the payment has to be a real declaration: one Android's header or libGTASA's DWARF has and ours lacks,
or one of ours neither has (#3296, [11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md)).
pay's and cnt's lists were per-unit DWARF diffs in scratch folders (Camera.cpp's and Stats.cpp's units only), so each
payment started with a new search.

**Try:** `tools/header-pool.py [HEADER...]`. For every header a fragile unit reads (the precompiled header's closure is
`units: all`), it reads ours, Android's `src/` copy and libGTASA's DWARF header (`../gtasa-android/build/dwarf-headers`,
from Android's `tools/dwarf2h.py`) with one scanner, and lists:
- `add A|D|AD`: a member, static, enumerator, typedef or free declaration Android (A) or the DWARF (D) has and ours
  doesn't, with its cost in symbols (11-19-1947's table: a body-less function 1 plus its parameters, a static member
  2, an enumerator 1). Mobile-only names are filtered out (touch, widgets, accelerometer, mobile settings, the
  PostEffects mobile filters, network messages and the tasks' network `CreateTask`/`GetPool*`); `--mobile` lists them
  marked;
- `drop`: a declaration of ours neither has. Those PC's code or data defines (any symbol in config/'s rows) are left
  out, as removing them can't be right; `--all` shows them, and placeholders (`field_*`, `_pad*`, `unk*`) are marked;
  a name that is one of libGTASA's strings is left out too: dwarf2h's headers miss some DWARF names (an anonymous
  enum's enumerators, such as ColTriangle.h's `COLTRIANGLE_AXIS_*`; a constructor isn't checked, as its class's name
  always matches), and about 40 of the first list's 162 removals were such names;
- a declaration ours has in another header is a move, not an add, and is left out (`--all` shows it). Enumerators are
  keyed by their enclosing scope, so an anonymous enum against a named one isn't a difference.

`--tsv` gives one row per declaration with the fragile units that read the header. On d86537224 the 139 headers have
about 1,000 additions (most of them DWARF members of classes ours declares only in part: Pad.h 67, TaskBasic.h 63,
PostEffects.h's save structure 72, cheat.h 90) and 160 removals. A rename (ModelIndices.h's `miKmbAtm3` for Android's
`MI_ATM`) shows as one of each and costs nothing. It's a scanner, not a compiler: check a row against the header
before using it, and measure every payment with try-func and a full build.

The first payment found with it: handlingMgr.h's `extern char VehicleNames[...]` is ours alone. Android declares it in
Init_overlay.cpp (its :134, `// defined in handlingMgr.cpp`), the one unit that reads it besides its definition. Moving
it there is -1 in every unit that reads handlingMgr.h, and pays for Android's `GAME_AIR_RESISTANCE_MASS` (handlingMgr.h:13)
in its place. A file-scope `static const float` costs 1, not 2: try-func had Stats.cpp's 55a780 failing at +1 and
PedGroup.cpp's 5f8180 keeping, which is what the map said for +1, not for +2.

`count-windows.py` sweeps all 19 known fragile functions now: StencilShadows.cpp's 710d50 (#3697's list), and carai's
41da30, carctrl's 42f3c0 and streaming's 4087e0, which break by declaration order rather than by the count but are
cheap to check with it.

**A removal pays in place too (nmx #3754, lnk2 #3756, pay11).** Dropping one declaration from a header in the
precompiled header's closure is -1 in every unit's stream, so it moves every fragile unit at once. A try that only
compiles the edited file shows nothing. nmx made sprite2d.cpp read `TempVertexBuffer.m_2d` and dropped sprite2d.h's
`extern ... radiosityVertexBuffer`. sprite2d.cpp alone matched, but the full build broke carctrl's 430050
GenerateOneRandomCar (2396 bytes) and Stats' 55a780 ConstructStatLine (3 bytes), and it was reverted. #3756 landed it
with a backed +1 for carctrl: Android's `static void GenerateFile();` in roadblocks.h (Android's :40, after Init; no
libGTASA unit defines it, roadblocks.h:40-43). nmx paid its own header removal in place. Dropping ModelIndices.h's
`miGrassplant` (the uses now read ModelIndices.cpp's `MI_GRASSPLANT`, the DWARF name) was paid by Android's
`extern UInt16 MI_RHYMESBOOK;` at the same spot (Android's ModelIndices.h:158, right after `MI_GANG_SMOKE`, our
`miCjCiggy`; ModelIndices.h:76-77). So:

- pay a removal with an addition from the same header, or from one at the same point in the stream, in the same PR;
- run `count-windows.py` or cwprobe and the full build. Whole-file try-func of the edited unit isn't enough.

A use moved to a header the unit already reads costs 0. `bHideStatUpdateMessages` became `TheCamera.m_WideScreenOn`
in #3756 with no payment, as Stats.cpp reads Camera.h through BaseModelInfo.h.

Spare backed payments pay11 found and didn't use. Don't land them alone as filler; each needs its own measurement:
- just after sprite2d.h in the precompiled header: `CLoadingScreen::IsPaused()` and `Paused()` (DWARF
  loadingscreen.h:31 and :36, Android's :43 and :46; neither is a PC function), +1 each;
- in Stats.cpp's own stream: `CCheat::DoDebugCheats()` (DWARF cheat.h:325, Android's :131), `ShowChaseStatCheat()`
  (:240, Android's :85) and `FixCarCheat()` (:258, Android's :102), none of them in functions.csv, +1 each.

pay11's cwprobe rooms after #3755 and #3756 were: Stats -1..0, carctrl 0..+32, Camera -8..+2, ControllerConfig -1..+1,
PedGroup -3..+2, AEPoliceScanner 0..+12 and StencilShadows -12..+12. #3756's -1 in the precompiled header moved most
windows up by one.
