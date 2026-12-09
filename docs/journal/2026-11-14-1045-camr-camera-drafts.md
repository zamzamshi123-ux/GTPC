# 2026-11-14: camr, the three closest Camera.cpp drafts

**Done**
- 512b10 CCam::Process_AttachedCam (4 bytes, the two x terms) and 5105c0 CCam::Process_M16_1stPerson (8 masked
  instructions) measured with the logging compiler's commute lines. Both drafts' comments record the numbers. Neither
  matches.
- 512b10: the gap between the two sums' operator+= `this` temporaries is 4 for any count of locals, and the original
  needs 0 mod 8, so locals can't fix it (symptom 2026-11-14-1045). solo33's 5-int reading was the wrong way round: with 5
  ints the second sum is the original's and the first isn't.
- 5105c0 down to 3 masked instructions (one hunk) with the DWARF's fSensitivityX/fSensitivityY in both stick arms
  (four named single-use floats, same code): fRate and fAngTime are then numbered past the first pool, which fixes the
  beta blend and both bump products. The byte count went up (147 -> 2712) only because the function is now 8 bytes
  short. What's left is the alpha blend's x87 spill (the original stores the new StickAlphaOffset to a slot, stores
  AlphaSpeed, and reloads it). Ten assignment forms and a parentheses search didn't move it. The original calls
  SniperZoomIn after SniperZoomOut returned true if the wheel moved, so the DWARF's bZoomOut/bZoomIn fit as locals too
  (same code), but they aren't needed.

**Left**
- 51b850 Process_DW_BirdyCam: 8 masked instructions with stack offsets masked, but `frame-model.py original` shows
  most of the frame's slots moved, not just the two arrays. The DWARF's unused `CEntity *pFoundEntity[2]` changes
  nothing. Not worked further.
- 512b10: find what gives 4 more (or fewer) temporaries between the sums. 5105c0: the alpha spill (x87 node tv2194).

**Note:** a try-func byte count goes up when a draft's size changes, even when it gets closer. Compare masked counts
(`tools/rank-drafts.py --stack`) instead.

**Tools**
- A logging compile of Camera.cpp cut after the function under study (lines 1..N) takes ~7 s against ~33 s for the whole
  file, and C2's numbers are per function, so they're unchanged.
