# 2026-11-18: fm-3153, FindNextNodeWandering's ternary Max: blocked on VC10 (notes only)

**Done:** picked up #3153 (`FAKEMATCH_Max` in src/Game/Control/pathfind.cpp, `CPathFind::FindNextNodeWandering`,
451b70, dual with Steam's 4557c0). No variants measured, and the tag and code are unchanged.

- **The cl 13 side can't tell the forms apart.** The compact exe's code is `equivalent` with either Maths.h's
  `CMaths::Max` (if/else) or the file-local ternary helper, as the issue records. So a build with each form matches
  either way, and `build.py`/`try-func.py --all` can't judge a candidate.
- **The VC10 side needs tools that weren't on this machine.** Every candidate has to be judged by `tools/dual.py
  src/Game/Control/pathfind.cpp 451b70 --diff` against Steam's x/y load order at +c7. That needs `deps/vc10` (Visual C++
  2010 SP1, tools/vc10.py) and `deps/steam/gta-sa.exe` (or `GTASA_STEAM_EXE`). Neither was on this machine: not in
  the deps junction's target, the other checkouts' deps, the Steam install, or any deps folder at the top of the X:
  drive, and the variable was unset. `dual.py` stops at "No VC10 in deps/vc10".
- **Setup notes for this machine:** `python3` is the Microsoft Store stub (use `python`). `build.py` needs
  `/c/msys64/opt/bin` on PATH for `i686-w64-mingw32-ld`. With both, the build ends in `matches`.

**Next:** for whoever has VC10 and the Steam exe, these are forms not recorded as tried in docs/ (docs/symptoms/2026-11-14-0927 tried only Maths.h variants) that keep the call `CMaths::Max(...)`:
the Max's operands bound to locals first, the `Width / 8.0f` operand computed before the Magnitude, the two sides of
`>` swapped (`Max(...) < Magnitude()`), and the subtraction bound to a `CVector` local before `.Magnitude()`. If
none gives Steam's order, the function goes back to `equivalent`, as the issue says.

Refs #3153.
