# 2026-11-26: #3750 (npch2) cutscenecamera.cpp without the precompiled header, and three units whose `.bss` proves it

**Asked:** the maintainer approved (2026-11-26) measuring mtx's four other candidates for `NO_PCH_UNITS`, each held on
a `.pch` inline by a measured shortfall: AnimManager.cpp (1,344 B), Timer.cpp (7,106), cutscenecamera.cpp (1,409) and
loadingscreen.cpp (16,267). A unit goes on the list only if, built without the header, its function order improves,
its bytes match, its `.bss` order is still the original's and every count-fragile function still matches.

**Answer:** cutscenecamera.cpp passes and is on the list; the other three fail on their `.bss`. The game's functions out
of place go from 87 to **86** of 11735, in 44 objects (45).

**Baseline:** 70bca1089, `matches`; `link7.py --compare` 87 of 11735.

## Measured

Each unit compiled with no `/FI` and no `/Yu` (npch's kit: `percount.py`, pchm2's `bss17.py`, which reads each `.bss`
symbol's original address back through the matched functions' DIR32s).

| unit | out of place, `/Yu` → none | `.bss` symbols out of the original's order, `/Yu` → none | verdict |
|-|-|-|-|
| AnimManager.cpp | 1 → 1 | 0 → 5 of 8 | fails: order and `.bss` |
| Timer.cpp | 1 → 0 | 0 → 17 of 24 | fails: `.bss`, and the build stops at the data rows (`timerDef`'s section 112 bytes, config/data/ 100) |
| cutscenecamera.cpp | 1 → 0 (with the move below) | 0 → 0 of 7, the same sequence | passes |
| loadingscreen.cpp | 2 → 0 | 0 → 16 of 27 (28 symbols) | fails: `.bss` |

- **AnimManager.cpp:** without the header, both GetAnimation overloads come out first; the name one (4d42f0) is then
  early instead of late, so 1 stays 1. Its `.bss` (`ms_numAnimAssocDefinitions` first in the original, b4ea28) is
  pchbss's case: AnimManager.h's inlines read those statics, and only the precompiled header leaves them among the
  file's own definitions (docs/symptoms/2026-11-20-0421-*).
- **Timer.cpp and loadingscreen.cpp:** the order would improve, but their `.bss` breaks, as pchx found for Timer.h and
  pchbss for loadingscreen.h (docs/symptoms/2026-11-25-1846-*). Many symbols each, so the `.bss` proves `/Yu` for both.
- **cutscenecamera.cpp:** without the header FindSplinePathPositionVector (held on CVector::operator+=) comes out in
  place, but LoadPathSplines then waits for DeleteCutSceneCamDataMemory, which it calls and which was defined after it,
  and comes out after Process_FlyBy: still 1. With DeleteCutSceneCamDataMemory defined ahead of it, the file is in the
  original's address order (5b2090, 5b2330, 5b24a0, 5b24d0, 5b25f0) and the unit is at 0. Under `/Yu` the move alone
  leaves it at 1 (FindSplinePathPositionVector held), so both are needed. Android defines LoadPathSplines first and
  DeleteCutSceneCamDataMemory last; ord2 (#3766) had already put ours in the emission order but for this pair. A
  comment at the definition says so. Its 7 `.bss` symbols (Process_FlyBy's six statics and Camera.h's
  `MIN_HORIZONTAL_ACCEL`) come out in the same order as under `/Yu`, all in place. It includes what it needs: it
  compiled as it is.

## Done

- build.py: cutscenecamera.cpp in `NO_PCH_UNITS` with its evidence; the list's journal line cites this entry.
- src/Game/Core/cutscenecamera.cpp: DeleteCutSceneCamDataMemory moved ahead of LoadPathSplines.
- ide/vs2002/game.vcproj regenerated (gen-ide.py: "Not Using Precompiled Headers", `$(NoInherit)` forced includes).
- docs/decompiling.md's no-PCH paragraph has the four results.
- Whole tree: `try-func.py --all` 0 failed; `link7.py --compare` 86 of 11735 in 44 objects; `.bss` 241 of 241,
  `.rdata` 304 of 333, `.data` 215 of 216, COMDATs from the wrong run 0 of 16173, as on main. `count-windows.py`
  (-8..+8): every count-fragile function matches at 0 with its windows; none of them is in cutscenecamera.cpp, and a
  unit's symbol numbers are its own.

## Decided

- Only cutscenecamera.cpp is added. AnimManager.cpp, Timer.cpp and loadingscreen.cpp stay under `/Yu`, which their
  `.bss` says they were built with, like font.cpp and TxdLoad.cpp. Their held functions are a question of what their
  original units had ahead of them, not of the precompiled header.

## Next

- The 86 left are mtx's census less cutscenecamera.cpp's 1.
- Scratch: scratchpad/npch2/ (percount, bss-base.json, bss-nopch.json, percount-nopch-all4.txt), backed up to
  ~/.cache/gtasa-maintainer/npch2/.
