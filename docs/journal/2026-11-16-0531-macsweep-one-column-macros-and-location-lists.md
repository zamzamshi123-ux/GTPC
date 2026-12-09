# 2026-11-16: macsweep, one-column macros and location lists

**Done:** the two sweeps fm1 (#2777) left open.

- **One-column macros.** `tools/line-diff.py --drafts --fakematch` (112 of 212 functions compile in Android's file),
  then a scan of every libGTASA line whose two or more arithmetic instructions, integer and float with `vcvt` and
  `vneg` counted (fm1 counted only `vadd`/`vsub`/`vmul`/`vdiv`), all sit at one column while our rows spread them.
  - No tagged site is a one-column expression. #2751's RandomRot, #2302's brackets, #1766's GetClockTime and the
    rest have their operators at two or more columns, so their tags stay.
  - Written out and now macros: the FOV eases of `CCamera::ProcessFOVLerp` (50d510), `CCam::Process_DW_CamManCam`
    (51b120) and `Process_DW_PlaneSpotterCam` (51c250) use #2777's eased lerp, `UNK_MACRO_51B850`, which moves ahead
    of ProcessFOVLerp with `CLAMP`. The two cameras' clamps go on their declarations' lines, where libGTASA has them.
    `FxEmitterBP_c::Render` (4a2c40) uses `MIN(1.0f, x)` and `MAX(0.0f, m)` per colour. All of these still match.
    The draft `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0) uses Android's `MIN`, with the same bytes.
- **Location lists.** `ProcessCommands700To799`'s temp_float (#1273, two sites) has libGTASA's `DW_AT_const_value 0`,
  the only float of the function with that value, so its tag is off (comment only). The DWARF can't back the forms
  of #1118 (the lists name Android's pGlobalVar/pGlobalVar2), #1751, #2113, #2529, #2503 and #2658. The other tagged
  locals aren't in the DWARF.

**Learned:** a clamp written on a line of its own, where libGTASA has none, is a macro on the declaration's line
(symptom 2026-11-16-0531-*). cl 13 gives the same bytes for `CLAMP` and for its body as a separate statement.

**Next:** `ProcessVectorTrackLinear`/`ProcessVectorMoveLinear` (50d350, 50d430) have each smooth arm's x, y and z
operators at one column on one line (16929:27, 16950:26), so a vector-level macro is possible, but its bounds aren't
clear. #2514's three DistBetweenLinks location lists could say which loop's divisor goes through the local. Verdicts
per site: nearmiss/macro-loclist.txt (local notes).
