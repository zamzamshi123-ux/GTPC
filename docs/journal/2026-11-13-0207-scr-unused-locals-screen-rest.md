# 2026-11-13: scr, the unused-locals screen over the rest of the cl 13 game drafts

**Done:** ran helpers/tiny7/screen.py (0 to 47 unused valued ints at the top, one batch per draft) over the 85 cl 13
game drafts from nearmiss/abs-gaps2.txt that tiny7 (#2102) hadn't screened, leaving out drafts named in an issue
comment in the last 6 hours and units open zsrv PRs touch (#2097, #2019) and Camera.cpp. Results:
helpers/tiny7/screen4.txt and screen4.out (about 25 minutes). 15 moved, 1 failed to parse (45c4b0):

- matched: ProcessCommands2000To2099 (472310) with Android's DISPLAY_TEXT_WITH_FLOAT x/y locals (its call to 41c960
  needed the `carFollowCar` label renamed to CCarAI::TellCarToFollowOtherCar's Itanium name, which Android's case
  calls there); PickNextNodeToFollowPath (427740) with 15 unused locals (FAKEMATCH #2104, window 11 and 13 to 17).
- closer with Android's own text: PrintMap (575130) 16 -> 8 (StretchX/StretchY's new_size local), CPlane::PreRender
  (6c94a0) 17 -> 14 (two unused CVectors), FxEmitterBP_c::Render (4a2c40) 19 -> 13 (fade constants).
- moved only with probes, notes in the comments: PickNextNodeToChaseCar (426ef0) 166 -> 95 at 2,
  ProcessCommands1200To1299 (48b590) 5 -> 0 instructions at 10+ but its slots stay.
- moved, not worked (best count, normalised instructions): 41da30 UpdateCarAI 48 -> 22 (7), 45f380
  PlayBackThisFrameInterpolation 546 -> 192 (22), 5f3dd0 358 -> 267 (7), 738b20 255 -> 239 (30), 6513a0 81 -> 71
  (18), 42de80 473 -> 460 (6), 6f86a0 79 -> 75 (3), 688a90 184 -> 178 (3), 4629e0 149 -> 148, 4b7cd0 72 -> 71,
  4caea0 (d3d9raster.c) 375 -> 371 but 662 -> 390 with stack offsets (5+).

**Next:** the three PickNextNode drafts all move with the count, so a cause they share (a pathfind.h inline's locals,
or a statement all three write the same way) would likely settle #2104 and help 426ef0/42de80. 45f380's move is large
for a function whose known difference is an inlining decision (ScaleAll): worth a look with the logging compiler.
