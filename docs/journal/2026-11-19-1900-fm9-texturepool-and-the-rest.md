# 2026-11-19: fm9, TexturePool.cpp split from RwCam.cpp; the doom aims' Dist sums as libGTASA's columns have them

**Done:** the second part of fm9's pass over the FAKEMATCH cleanup issues in Weapons, Pipes, RwStuff, win and
Collision. No tag goes, and the exes' bytes don't change.

- **TexturePool.cpp.** PC's RwCam.cpp range (72fc70-730e50) is CameraSize and CameraDestroy, and then the D3D9
  texture and index buffer pools (72fe10 on). The pools' own inline copies come first (the pool constructors and
  getters at 72fe10-72fe70), so they're a separate object. libGTASA has a code-less `RwStuff\TexturePool.cpp` CU right
  after RwCam.cpp, as it has `CustomPipelinesCommon.cpp` after CustomCarEnvMapPipeline.cpp (#3021, fm9's first part).
  The pool code moves to src/Game/RwStuff/TexturePool.cpp. Its rows move with it: matched, labels, aliases, functions.csv,
  and gbD3DPoolsEnabled's `.data` row. Both units match.
  - #2035's natural loops in the new unit give the same bytes as before. A single read into the counter is 11 bytes
    off, the counter first 7, and the for/while forms 27. So the unit doesn't explain the tag, and it stays.
- **DoDoomAiming (73cdc0) and DoTankDoomAiming (73d1e0).** `Dist = CMaths::Sqrt(HorizontalDist * HorizontalDist +
  VerticalDist * VerticalDist);` is Android's order. line-diff had the swapped order as each function's only hunk of
  ours alone: libGTASA's 2985 and 3067 have the columns of Android's text. The bytes are the same either way. #2011's
  fRange tag stays: passed straight it's still 48 bytes off, and the local without brackets is still 20.

**Measured, not fixed** (notes are on the issues):
- **#2978.** osw.cpp tests `vm.flags & rwVIDEOMODEEXCLUSIVE` plainly five times. That's a precedent against
  constant-first, not a form that matches. A nested `if`, an early `continue` and a `RwBool` local are all 222 bytes off.
- **#2390.** libGTASA's next function is declared at 1235, and the write's return is at 1232:3. That leaves no room on
  mobile for a fallback after the `if`.
- **#2403.** VecTarget's block (1949) covers only AddTrace (1951), and 1950 has no row.
- **#2926** (closed since by #3471's ruling 7). libGTASA's MemoryMgr.cpp has nothing compiled between its globals
  (34-36) and Init (212). That's where PC has the three functions, so they're MemoryMgr.cpp's own, but still nameless.

Read only, with no new lead from rows, DWARF, CU order or precedents: #1164, #2269 (the scale's rows have no caller
column), #2659, #3136, #3138, #2670, #2726, #2892, #2252, #2869, #2344, #2721, #3017, and #3377 (libGTASA's
ms_colModelCutObj is `CColModel[20]`, as ours). I skipped #2820 (zsrv measured it at 14:44). Closed by the
maintainer's rulings during the pass: #614 (#3469) and #2927, #2928, #2929, #2950 (#3471).

**Learned:** the order of libGTASA's CUs, its code-less ones included, is a map of PC's object order within a folder.
A code-less CU sits next to a run of PC-only code that ours has in the neighbouring file. Check that before calling a
helper's file unknown.
