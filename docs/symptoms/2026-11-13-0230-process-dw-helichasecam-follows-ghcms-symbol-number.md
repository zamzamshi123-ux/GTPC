# Process_DW_HeliChaseCam follows gHCM's symbol number, and a draft's own count differs from the matching build's

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: locals

**Symptom:** `CCam::Process_DW_HeliChaseCam` (51a740) matched under `try-func.py --flags /DNONMATCHING` but not on
`--accept`: after the line-of-sight search the original reloads `this` into ebx before `curTime` into edi
(`mov ebx, [esp+18h]; mov edi, [esp+44h]`), and ours the other way round (4 bytes).

**Seen:** it depends on the symbol number of `extern CHeliCamSettings gHCM[1];`, mod 64. With N `void zzPadN();` lines
just ahead of the `extern`, matching and draft compiles give the same map: the function matches while gHCM's bucket is
0-2 or 7-19, and not at 3-6 or 20-63. The constants it lets go, from the logging compiler (`constants` lines): 1.0f and 0
(bucket 0), 1 and gHCM, 2, 3, 7, 20 and `gHandShaker`, 100 (36), 56, 16383 (63).

The two compiles number gHCM differently: under `/DNONMATCHING` the drafts ahead of it in Camera.cpp declare their
symbols too, and gHCM was bucket 1 (a match); in the matching build it's 51. So a draft can match in its own compile and
fail on accept, and every draft above gHCM that later matches moves it.

Where Android defines it (just ahead of the function) it's 51; after `CHeliCamSettings`'s class 52; after its methods
it doesn't match either. After `gForceCamBehindPlayer`, ahead of `AvoidTheGeometry`'s statics, it's 14 and the function matches, with room for
7 fewer and 5 more symbols ahead of it: that's where it is, as FAKEMATCH #2103.

Accepting it and `Process_DW_PlaneSpotterCam` also renumbered the guard variables (`$S<n>`) of the function statics
after them (PlaneCam3, CameraColDetAndReact, CopyCameraMatrixToRWCam, CalculateGroundHeight, and HeliChaseCam's own in
the non-matching build): the link then names each one missing, and it takes a row in `config/aliases` with the label
the function's other guard rows have.

**Try:** compare a Camera.cpp draft without `/DNONMATCHING` (a copy of the function outside the `#ifdef`) before
counting it done. If HeliChaseCam flips after a change above line 9100, move gHCM's `extern` so its number is 7-19 again
(`python3 tools/il-dump.py src/Game/Core/Camera.cpp --function '?Process_DW_HeliChaseCam@CCam@@QAE_N_N@Z'`).

**Later (hc1, 2026-11-13):** a flip with two header changes in (Ped.h's `sub_5DF000`, PedIntelligence.h's
`GetMaxNumVehiclesInRange`), "either alone leaves it", looked like a second symbol's crossing. It wasn't: gHCM was at
19 on main by then, not 14 (five header symbols had come in since it was placed), and the second change made it 20,
let go after the constant 20 instead of before it. Read its number with `il-dump.py` before looking for anything else.
It's now ahead of `ACQUIRED_FREEAIM_STATIC_LIM_A`, at 13, with room for 6 more and 6 fewer symbols ahead of it.

gHandShaker's bucket does have a say, though not in that flip: with N declarations ahead of the whole file (which move
both), HeliChaseCam also matches with gHCM at 23-30 while gHandShaker is at 0-7, outside the window above, which was
measured with pads just ahead of gHCM's `extern` (gHandShaker still).

To sweep without editing the file: `try-func.py ... --flags '/FIZ:<a file of N declarations>'`. The forced include
counts as one symbol itself, so N lines move everything by N + 1. Don't sweep after a build that didn't match:
try-func then compares against that build.

**Later (cam2, 2026-11-13):** accepting `Process_DW_PlaneCam1` (51c760) and `Process_DW_PlaneCam2` (51cc30) moved it
again, by 24 and 12: a function's statics are numbered where its body is, so every accept above the `extern` moved it.
At the maintainer's request it's now ahead of every function with statics and of every draft, after
`gAllowScriptedFixedCameraCollision` (ahead of `CCam::Using3rdPersonMouseCam`), so only the headers and the few
declarations above it count. That place gives 4, in the window's hole; the early places measured were 62 (after the
includes), 61 (after `gHandShaker`), 53 (after `gIdleCam`), 54, 60, 4 and 3 (after `Process_Fixed`). Nine
`struct CameraPadN;` declarations ahead of it make it 13, with 6 fewer and 6 more symbols of room. `gHandShaker` (59) and
`TheText` (31) are declared ahead of it and didn't move. Accepts still renumber the static guards (`$S<n>`) of later
functions, which is a `config/aliases` row each time the link names one.
