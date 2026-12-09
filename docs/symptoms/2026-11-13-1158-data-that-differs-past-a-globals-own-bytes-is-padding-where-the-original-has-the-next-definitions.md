# Data that differs past a global's own bytes is padding where the original has the next definitions

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: data

**Symptom:** try-func says `data at 8cc538 differs: d007000000000000 against d00700009a99193f` for an `int32` whose
four bytes are right, and the function's code matches. `CCam::Process_AimWeapon` (521500) and
`ACQUIRED_FREEAIM_STATIC_LIM_B`.

**Try:** the comparison runs to the next symbol in the object's section, so the extra four bytes are ours: cl aligned
the next definition in the file (`PEDCAM_SET`, an array of structures, to 8) and left a gap, where the original has
three floats (8cc53c-8cc544). Those are `fTestShiftHeliCamTarget`, `CAR_FOV_START_SPEED` and `CAR_FOV_FADE_MULT`,
which the draft of Process_Cam_TwoPlayer_InCarAndShooting had defined much earlier in the file; Android defines them
after Process_AimWeapon and ahead of PEDCAM_SET, which is the data's order here too. Moved there (with `extern`s under
`NONMATCHING` for the draft that uses them earlier) the gap closes. So the data's order gives the definitions' order
in the source, and a gap in ours is a definition in the wrong place.

The same function's `data at 8cc4c0 differs` showed sixteen equal bytes, as only the start is printed:
AIMWEAPON_SETTINGS's rows 1 and 2 end in 0x3f1c61aa and 0x3f9c61aa, one ulp under Android's `0.6108653f` and
`1.2217306f`. `DEGTORAD(35.0f)` and `DEGTORAD(70.0f)` give the original's bytes: cl folds the macro in double and
rounds once, where the decimal literal read off another binary's float is the neighbour. When a table of angles is
one ulp out, write the angle in degrees through `DEGTORAD` (Maths.h's since #3908).
