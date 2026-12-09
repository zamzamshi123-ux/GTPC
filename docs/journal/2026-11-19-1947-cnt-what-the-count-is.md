# 2026-11-19: cnt, what the count-fragile functions' count is, and a tool that maps their windows

**Done:**
- docs/symptoms/2026-11-19-1947-* says what the number is. It's C1XX's per-unit symbol serial, and the symptom has
  each construct's cost. It shows that a precompiled header keeps the numbering, and that libGTASA's compile units can't
  give the original's headers.
- docs/decompiling.md's count-fragile section has a bullet on it. Its list now names 51b850 and the audio units' three
  functions.
- New `tools/count-windows.py`. It runs try-func on each count-fragile unit at every top-of-file shift in a range,
  and prints each function's window and its headroom either side. `--reads HEADER` lists the fragile units a header's
  includes reach, with no compile.

**Learned** (on 4ff8aa09e):
- Every symbol the front end creates takes the next number: types, members, the implicit special members, parameters,
  enumerators, typedefs, literals, and each file included for the first time. Re-includes, macros and comments take
  none. A scratch `/Yc` + `/Yu` build numbers the same as including the header in that place, and so does the same
  build with the header 8 symbols bigger.
- Hypothesis (d), a PCH of real headers, can't free the functions. It only adds headers ahead of each unit and reorders
  them, and a PCH holding the common headers would tie every fragile unit to every header in it.
- Hypothesis (c), libGTASA's DWARF of Camera.cpp's and Stats.cpp's units compared with clang's DWARF of ours, class by
  class. Android's extra members are mostly mobile: 123 controller widget actions, 114 CPad members, 43 PostEffects
  filters, 99 CCheat members, plus whole touch, settings and render-queue types. Taking them over would not be the PC
  original's count. What's left is the small pool of backed declarations agents already pay from.
- The windows on 4ff8aa09e, as top-of-file shifts from -16 to +15 (two try-funcs at a time, 13 minutes):

  | Function | Window |
  |---|---|
  | 5f8180 | -4..+1 |
  | 51a740 | -1..+1, +6..+15 |
  | 51b850 | to +6, +8.. |
  | 518500 | -11..+13 |
  | 52fe10 | 0, ±2, +4..+15, and scattered below |
  | 55a780 | -3..0, +3, +6, +7, +9..+11 |
  | 4e6c30 | ..+3 |
  | 4e6f60 | -5..+3 |
  | 430050 | -9..+9 |
  | 49b6a0, 5bd830 | all 32 |
  | 4c2610, 6f8170 | at least -12..+15 |

  ControllerConfig and Stats are the tightest of the units that read Pad.h.

**Decided:** the count can be hit but not derived. There is no global setting, numbering rule or wholesale header set
that makes these functions independent of what their units declare. What to do about it is the maintainer's call, in
#3045's PR and the report.

**Next:** see the recommendation in the PR. Either keep paying with backed declarations, mapped with count-windows.py,
or give the fragile functions a status of their own.
