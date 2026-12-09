# 2026-11-16: fm3, FAKEMATCH tags in the files line-diff can't compile, against libGTASA's columns by hand

**Done:** carried fm2's cleanup (#2793) into Camera.cpp, World.cpp, hud.cpp, carctrl.cpp and Automobile.cpp. These
files don't compile in Android's unit, so their rows came from `lines.py --cols` and the DWARF read directly, and the
candidate lines were compiled with r15c on their own, in small files that declare only what the line needs (a probe
script in fm3's scratch folder). There are 39 tagged sites; #2518's pad was skipped. 2 tags came off and 1 was added.
Each change is byte-exact in try-func and in the full build, and `try-func --all` passes:

- `CAutomobile::SetupSuspensionLines` (6a65d0, #2011): libGTASA's 656 has the unary minus at 13, the upper limit's
  load at 25, the add at 47 and the lower limit at 60. That is `posn.z += -pHandling->fSuspensionUpperLimit +
  pHandling->fSuspensionLowerLimit - pModelInfo->GetWheelScale(i==0 || i==2)*0.5f;`. The probe gives the same rows and
  operations, and a bracketed right-hand side gives neither. That line alone still leaves the 4 bytes. The other
  lines' columns give the rest. 677 and 681 have `4.0f*pHandling->fSuspensionForce`. 678 and 682 have `-fStart +
  fLength + pModelInfo->GetWheelScale(true)*0.5f` (`false` for the rear), whose 31- and 32-character operands are the
  calls. 690 has `-m_fHeightAboveRoad + ...`. The DWARF's `bool bFrontWheel = true;` (623, Android's too) goes in
  as well. With all of these the function matches without the bracket.
- `CCarCtrl::UpdateCarOnRails` (436540, #2730): Interp's bracket round the numerator's cast is the original's. Row
  3036 has the cast at 20, the subtraction at 53, the divide at 93 and the divisor's load at 95, so the divisor has
  no cast. `((float)(...)) / pVehicle->AutoPilot.TimeToGetToNextLink` still matches. The dead block keeps its tag.
- `CCam::Process_Editor` (50f3f0, #1766, tag added): rows 5276-5277 are at column 1. They read `Alpha += <11
  characters> * YValues / 50.0f;` and `Beta += <15> * XValues / 19.0f;`, so the untagged `DEGTORAD(YValues)` isn't
  the original's either. `DEGTORAD(1) * YValues / 50.0f` is 489 bytes off, and `(DEGTORAD(1.5f) * XValues /
  19.0f)` 477.

Tags: 2 removed (#2011 1, #2730 1), 1 added (#1766). No issue empties: #2011 keeps DoDoomAiming and #2730 the dead
block.

**Tried, tags kept** (each issue has the details):

- #2216, Process_AimWeapon: the location lists start both stick offsets at `DW_OP_constu 0` from the first
  statement. Android's text compiled gives no such range, so the original zeroes both. With Beta's zero too the
  function is far off.
- #2246: SetCamPositionForFixedMode is at 15769, so one `if` and its return fit there and Android's `||` is the
  original's.
- #1640: the `orien` initialiser is one row (6811:10). `{0.0f}` is 683 bytes off. The DWARF's unused outer
  `orien` changes nothing.
- #1223: there is no zero local in the block's DWARF.
- #2129, #2429 and #2103's ChoosePoliceCarModel: the rows fit both forms.
- #1985: libGTASA inlines the shared DotProduct at 11502.
- #2552: there is no local in the loop body's block.
- No rows to check: World.cpp's four DiCo lines (merged into the `if`'s row), and ImproveNearClip's lone call (all
  of its rows are in the inlines).
- Mobile rewrites, whose rows don't apply: hud.cpp's DrawRadar, DrawSubtitles, DrawHelpText and DrawPlayerInfo
  (DrawPlayerInfo isn't in libGTASA at all), and DrawCrossHairs' crosshair sizes (mobile has one square size).
- Pads and counts with no DWARF lead: #2103's declarations, #2756, #2104, #1328, #1689 and #2758.
- Not checked again: #2631 (zsrv's) and #2625 (the rows are Android's).

**Learned:** without line-diff, a line can be checked in a stand-alone file that declares only what the line needs:
compile it with r15c and read the rows with `llvm-dwarfdump --debug-line`. When a bracket can't be removed on its own
line, the other lines of the function can still take it away. Here the operand orders of the four other sums gave the
count the bracket had stood in for.
