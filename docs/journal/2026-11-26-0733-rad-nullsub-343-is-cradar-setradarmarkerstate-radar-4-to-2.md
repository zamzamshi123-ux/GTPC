# 2026-11-26: #3750 (rad) nullsub_343 is CRadar::SetRadarMarkerState, Radar.cpp 4 to 2

**Asked:** the maintainer approved (2026-11-26) cen's lead from ol0's trial
([census](2026-11-26-0810-cen-census-of-the-62.md),
[held symptom](../symptoms/2026-11-26-0320-a-call-to-a-later-defined-function-holds-its-caller-even-when-the-callee-compiles-to-nothing-and-libgtasas-definition-order-places-what-the-emission-model-cant.md)):
rename `nullsub_343` (585fe0) to `CRadar::SetRadarMarkerState` and have ClearActualBlip call it.

**Answer:** `link7.py --compare` goes from 62 to **60** of 11735 functions out of place, still in 37 of 473 objects.
Radar.cpp goes from 4 to 2. Same bytes, `.bss` 241 of 241, `.data` 215 of 216, `.rdata` 305 of 333, as before. No
count payment was needed.

**Baseline:** da8ede59c, `matches`, 62 of 11735.

## The name

- libGTASA (arm64) exports `_ZN6CRadar19SetRadarMarkerStateEih`, `CRadar::SetRadarMarkerState(int, unsigned char)`,
  at 527bfc. It is 4 bytes, a bare `ret`, as PC's 585fe0 is a bare `ret` (16 with its padding).
- Its DWARF declares it in Radar.h:322, between AddBlipToLegendList (320) and SetupAirstripBlips (323), and defines it in
  Radar.cpp:2925, ahead of DrawRadarSprite (3019).
- Android's text (its Radar.cpp:1716) is three CPool GetAt lookups whose results aren't used, and its ClearActualBlip
  calls `SetRadarMarkerState(ActualIndex, false)` first. libGTASA's ClearActualBlip has no rows on its lines 2230 to
  2245 (ol0), which is where that call compiles to nothing.
- PC's `Bool8` is `unsigned char`, so PC's mangling is `?SetRadarMarkerState@CRadar@@SAXHE@Z`. Nothing in PC's exe
  calls 585fe0, which fits a function every caller inlined away.

## The change

- Radar.h: the declaration after AddBlipToLegendList, as libGTASA's 320 to 322.
- Radar.cpp: Android's body, defined right before DrawRadarSprite, which is libGTASA's neighbour too. ClearActualBlip
  calls it first, as Android's does. The free `nullsub_343` and its comment are gone (#2916 was closed as
  unimprovable; the name and class are now known).
- config: functions.csv, link.txt, labels/Game/FrontEnd/Radar.csv and matched/Game/FrontEnd/Radar.csv renamed.

Where the definition goes matters:

| definition | Radar.cpp out of place |
|-|-|
| none (main) | 4: ClearActualBlip, nullsub_343, AddBlipToLegendList, CalculateCachedSinCos |
| at the end of the file, where nullsub_343 was | 3: SetRadarMarkerState comes out after DrawEntityBlip |
| before DrawRadarSprite | 2: AddBlipToLegendList and CalculateCachedSinCos |

SetRadarMarkerState waits on CPool::GetAt, so it comes out in the tail in definition order. ClearActualBlip waits on
it in either place, and so comes out after DrawEntityBlip, which is its place in the original.

## Count

The declaration is read by three count-fragile units: Init_overlay.cpp (5bd830), PedGroup.cpp (5f8180) and
streaming.cpp. All three still match under try-func and in the build. `count-windows.py` on the new tree: 5bd830 and 4087e0 match
at every shift from -4 to +4. 5f8180 matches at -4 to +1 and differs at -10 to -5. inl2 mapped it at -1 to +4, so the
declaration costs PedGroup.cpp 3 symbols, and 5f8180 keeps +1 of room upward. No other count-fragile unit reads
Radar.h (`--reads FrontEnd/Radar.h`), EventHandler.cpp included. No payment was needed.

## Next

Radar.cpp's two left (AddBlipToLegendList held in the original, CalculateCachedSinCos on GetPosition) have no known
lever (hin).
