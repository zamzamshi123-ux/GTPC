# 2026-11-25: #3750 (ord9) Camera.cpp's order past ProcessArrestCamOne, paid by Android's places

**Asked:** ord8's census left 16 of Camera.cpp's 221 functions out of place. ordc (#4112) found that the better orders
cross the count-fragile 518500, 51a740 and 51b850, and would need three or more backed symbols ahead of 518500's keys.
Find the payment.

**What crosses, measured.** reorder.py's free neighbour search (16 to 14 predicted) moves one function:
`IsTimeToExitThisDWCineyCamMode` goes from ahead of ProcessArrestCamOne to after Process_DW_CamManCam, which is
Android's place for it (its 14448, after CamManCam's 13592). Only 518500 then differs. il-dump shows what moved. The
function's 29 parameters and locals are numbered where it's defined, so the "BUSTED" literal goes 30 to 1 mod 64.
TheText, gHandShaker, gHCM and persistantLampPostPosBirdy stay where they were. A sweep of k `extern int` lines just
ahead of ProcessArrestCamOne (scratch `locshift.py`) found that only k = 7 kept all four functions: 0-6 fail 518500,
8 and up fail 51a740 or 51b850. So the move needs exactly 7 symbols there. A payment ahead of "BUSTED" alone would be
better, though, as long as it moves neither gHCM nor persistantLampPostPosBirdy.

**The payment is Android's order again.** Android defines `Process_1rstPersonPedOnPC` (its 4019),
`Process_FollowPedWithMouse` and `Process_WheelCam` ahead of ProcessArrestCamOne (5668). In ours they followed it, and
all three wait to the end of the unit anyway (census: LATE). Process_1rstPersonPedOnPC sits between ProcessArrestCamOne
and gHCM's definition. Moving it ahead of ProcessArrestCamOne, together with the five CVectors defined just above it
(vecHeadCamOffset is its own), moves "BUSTED" but not gHCM or the Birdy static. The result is "BUSTED" at 19 mod 64,
and all four fragile functions match. The CVectors are constructed globals, so they're laid out after the rest of
the file's .data in their own definition order, and that order is unchanged.

- Camera.cpp: **16 to 14** (census), the same bytes. `link7.py --compare` on origin/main 8d3350de7 goes from 161 to 159
  of 11735, and on a6a3dcc0c (hdr and the RenderWare units in) from 148 (hdr's 160 less #4130's 12) to 146 (72 objects).
- Four static guards are renumbered, and config/data/Game/Core/Camera.csv's rows are renamed as reorder.py does
  (HEAD's object against the new one, paired by scope).
- Count windows (`count-windows.py --only Camera.cpp --shifts -16:15`), before hdr (#4131): 518500 -11..+5 (main's
  -16..+5), 51a740 -5..+7, 51b120 -15..+15 and 51b850 -10..+15. The joint room was -5..+5, as on main. After merging
  #4131 (hdr's Camera.h home, Globals.h include, and the ConvertPedNode2BoneTag redeclaration, which now comes ahead
  of ProcessArrestCamOne with Process_1rstPersonPedOnPC: +2 on "BUSTED", now 15 mod 64): 518500 -7..+12, 51a740
  -1..+11, 51b120 -11..+15 and 51b850 -6..+15. The joint room is -1..+11, hdr's own. Locally (symbols between
  gHandShaker and ProcessArrestCamOne) it's 0..+8.
- Also measured:
  - FollowPedWithMouse and WheelCam moved too (all three in Android's place): 14, 0 failed, but the local room is only
    0..+3.
  - FollowPedWithMouse alone fails 518500.
  - A second reorder.py round from either order (predicted 13) fails 2 functions in each candidate.

## Gates

On origin/main a6a3dcc0c (#4130 and #4131 in) merged with this: `build.py` `matches`, original 23343eaae1b8ec10, patched equals
config/gta_sa_patched.sha256, `try-func.py --all` 0 failed, `--nonmatching --link-only` built, check-relocation 0
bytes with no pointer, `link7.py --nonmatching --check` 0, `gen-ide.py --check` 0, `check-build-tools.py` 0 problems.

## Learned

- A function's parameters and locals are numbered where it's defined. Moving a definition across a count-fragile
  function shifts that function's in-body keys by the moved function's symbol count. A waiting function (one that's
  emitted at the end whatever its place) moved the other way pays for it, and the emission order doesn't change.
  Moving a function from between two keys pays one key without moving the other.

## Left

- Camera.cpp's 14: PlaneCam1-3, HeliChaseCam, BirdyCam, ConeCastCollisionResolve, ProcessShake and
  CameraColDetAndReact are early, and the rest wait. No order reorder.py can find keeps the fragile functions, and
  one would need payments across the whole map (ordc's 51a740/51b850 note).

Scratch: scratchpad/ord9/ (`locshift.py`, `mvblock.py`, `doren.py` for the guard renames, `ro9.py` = reorder.py
saving each candidate), backed up to ~/.cache/gtasa-maintainer/ord9/.
