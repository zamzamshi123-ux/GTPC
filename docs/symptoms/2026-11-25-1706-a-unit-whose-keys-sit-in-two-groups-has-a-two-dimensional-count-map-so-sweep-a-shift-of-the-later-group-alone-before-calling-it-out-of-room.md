# A unit whose keys sit in two groups has a two-dimensional count map, so sweep a shift of the later group alone before calling it out of room

Family: tools

**Symptom:** a count-fragile function has almost no room on the uniform (top-of-file) map, so no honest header change
it reads can land. Stats' ConstructStatLine (55a780) was at -1..+0 on main 2f180b294, and ControllerConfig's 52fe10 at
-10..+1. Both have keys in two groups with headers read between them, and the uniform map only moves both groups
together:

- Stats 55a780: StatsDisplayList.h's eight lists (symbols 27644-27651), then 48 string literals (30266-30566;
  cwbase on 87975575d).
- ControllerConfig 52fe10: TheText (text.h:108, 72906), then 37 literals (79930-80024).

A header read between the two groups moves only the later one, which
[11-21-0444](2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md)
already says makes cwpredict answer UNKNOWN. Camera.cpp's three windows were mapped jointly the same way
([11-14-2140](2026-11-14-2140-camera-cpps-three-windows-mapped-jointly-arrestcamone-on-thetext-and-busted-helichasecam-on-ghcm-and-ghandshaker.md)).

**Try:** sweep both axes. wid (#4144, 2026-11-25; `~/.cache/gtasa-pc/fm/wid/k/`) did it with `sw2.py`. U is a uniform
pad force-included ahead of the precompiled header. L is a pad include placed after a given line of the unit, so it
moves only the keys after it. The L shifts run one at a time and the U shifts in parallel.

- **Stats** (about 4000 compiles; `stats2d.json`, `stats2d-full.json`). At (0, 0) the uniform room is -1..+0. A
  literal-only shift of L = -21 gives ±3 or ±4 of uniform room for U from -1 to +3. U = -4 with L = +8, and U = -5 with
  L = +26 or +27, give ±2.
- **ControllerConfig** (U -24..+8 by L 0..63; `cc2d.json`). The map is mostly diagonal in the literals' own shift
  A = U + L. Its wide band is at A = -4..-8, with TheText fixed, and a uniform -4..-6 there gives ±4 to 6.

Then find levers that move each group on its own, and price each with il-dump:

- A header read after the split moves the later group only. font.h is read only by Stats (after its split),
  ControllerConfig (before text.h, so uniformly there) and Init_overlay.
- A header read before the split moves both. FileLoader.h is read only by Stats (before its split), Init_overlay,
  SurfaceTable and shopping. Every other header Stats reads after its split is read by Camera too
  (`wid/k/readers.py`).
- Moving the earlier group's include moves that group only. wid measured StatsDisplayList.h at 18 positions in
  Stats.cpp with il-dump (`sdlpos.txt`). Mod 64 against its old place, after RadioStations.h, Android's place right
  after Stats.h is -27, ahead of FileMgr.h -49, after hud.h +22 and at the end +30.
- Header costs are irregular mod 64, so measure each one rather than adding up declarations. In Stats' stream after
  its split, hud.h costs 214, AudioEngine.h 603, Pad.h 640 (0 mod 64), menusystem.h 163, text.h 164, font.h 260 and
  Debug.h 98.

wid's search (`stsearch.py`: include positions by FileLoader.h subsets by font.h) found StatsDisplayList.h ahead of
FileMgr.h (-49 on the lists), FileLoader.h -13 and font.h -6 best, for Stats -5..+3. ControllerConfig went to -4..+7
from font.h's -6 alone. The payments are DWARF-only declarations left out
([11-25-1706 (left out)](2026-11-25-1706-a-dwarf-only-declaration-nothing-defines-can-be-left-out-to-widen-a-room-as-well-as-put-in-to-pay-for-a-move.md)).
The include now sits at Stats.cpp:21, after FileLoader.h, with comments at Stats.cpp:18-20 and 47-53. Android's
Stats.cpp has it second, right after Stats.h (Android's Stats.cpp:19). Ours keeps it behind fourteen headers Android
reads after it, so only its order against FileMgr.h, localisation.h, WeaponInfo.h and RadioStations.h is Android's.
aud61 counted 84 order inversions against Android's include list where there were 88. An include order is readable
either way.

The rooms on 690b6c7ab (#4144 merged; aud61's cwprobe `--full`, identical to wid's) are in
[11-24-1647 (rooms)](2026-11-24-1647-after-4095-four-fragile-units-have-no-upward-room-and-camera-has-two-symbols-downward-so-a-change-to-a-shared-header-has-to-be-measured-on-every-unit.md).

**Issues:** #3750 and #4061 (enabling work: Stats and ControllerConfig had no room on one side). Camera's 51a740 was
not reached: no backed lever from outside Camera.cpp adds symbols ahead of gHCM (see
[11-25-1543 (stand-in)](2026-11-25-1543-a-stand-ins-signature-is-read-from-the-exes-call-sites-so-fix-the-home-declaration-and-price-the-dropped-parameters-in-the-fragile-units.md)).
