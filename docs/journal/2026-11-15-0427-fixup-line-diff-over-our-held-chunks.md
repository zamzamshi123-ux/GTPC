# 2026-11-15: fixup, line-diff over the matched functions of our held chunks

**Done**
- Ran `tools/line-diff-fixup.py` over every `matching` function of 40 bytes or more in WaterLevel, cargen, Trailer, Heli,
  carctrl, Automobile, Radar, PedGroup, Camera and the thirteen script files (871 functions, 738 compiled), and grepped
  the same files for constant-only brackets (Z5a). Switched to the original's form (each matches, and the whole file):
  - `CWaterLevel::TestQuadToGetWaterLevel` (6e5bb0) and `TestTriangleToGetWaterLevel` (6e5e90): every product as
    `(difference) * factor`, the order libGTASA's columns give (1384-1395, 1412-1423, 1483-1494, 1520-1531; symptom
    2026-11-15-0427).
  - `CCarGenerator::CheckIfWithinRangeOfAnyPlayers` (6f2f40): Android's order (no `else` after the height test, the
    range test as Android's positive block with the far-from-player reset after it), and the area test as one
    `if ((...) || (...)) return false;` on two lines (705, 706). Android's two `if`s are 79 bytes off: they lay out an
    early return block, where the original's failures jump to the shared `return false` at the end.
  - `CTrailer::CTrailer` (6d03a0): `m_vehicleType` first (113); `CTrailer::PreRender` (6cfac0): `SetTranslate(posn)`.
  - DEGTORAD/RADTODEG as function-like macros where every operation of a conversion sits at one column: script3's SIN and
    COS commands (5907, 5922), script11 (SetOrientation, the attached-camera headings, m_fAttachHeadingLimit), script2's
    heading commands, script7, script8 (including `RADTODEG(temp_float)` at 4921, whose vmul and vdiv share column
    17), script9's three TempVec lines, script.cpp's SET_CAR_HEADING, script4's GET_OBJECT_HEADING (1333) and
    `CCamera::Process`' drunk angle (12765). Each file that lacked them got Android's definitions; RADTODEG(x) shadows
    Maths.h's constant there, as gamelogic.cpp's does.
  - `CAutomobile::GetCarRoll` (6a6010): `fRoll = RADTODEG(CMaths::ATan2(...)); return fRoll;` (11795, 11797);
    `TellPlaneToGoToCoors` (6a2470): Android's `MAX`, which removes the inlined Max line-diff showed.
- `CWaterLevel::TestTriangleToGetWaterLevel`'s FAKEMATCH (#2503) stays: in place `(1.0f - AlongX)` is 76 bytes off
  (Android's early returns and a tail in each arm, which the rows support as their tails have line 0, 90); its note now
  records the columns.

**Not changed**
- `CHeli::PreRender`'s rotor if/else: line 903 has both arms' code at column 7 and the compare at 22 (a clang merge of
  two arms on one line keeps its line), but writing it on one line gives other columns, and no form tried explained
  column 7. Left as is.
- `CPedGroupIntelligence::Process`: Android's resync loop (with `int i;` ahead of it, a Bool8, or MAX_NUM_MEMBERS as the
  bound) is still 2 bytes off; the written-out form stays, its note extended.
- `MAX` for carctrl's FlyAIHeliInCertainDirection height (2146 bytes off, the macro reads its arguments twice) and
  Camera's Process_FollowCar_SA distance (matches, but adds a line-diff hunk).
- The `m_pMat->GetForward()` reads in carctrl: Android's `GetMatrix()` allocates; PC's code doesn't.
- `CCarGenerator::DoInternalProcessing`'s `GenerateCount != 0xffff` (Android's) is 46 bytes off.
- Camera's `((Sin((270 - t * 180) * PI / 180) + 1) * 0.5f)` smoothing lines are one column each in the original
  (a macro whose name and body are unknown); left.
