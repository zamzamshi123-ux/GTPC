# 2026-11-19: cnt, CPad::GetVehicleMouseLook in Pad.h, paid by Android's body-less mouse JustUps (#3045)

**Done:**
- `CPad::GetVehicleMouseLook` now has its body in the class in Pad.h, where libGTASA declares it (Pad.h:565).
  Camera.cpp's inline copy and its FAKEMATCH tag are gone. #3045's other body, `DisableControlsShortCut`, was already
  in Pad.h.
- What pays for it: Android's Pad.h declares `GetRightMouseButtonJustUp`, `GetMiddleMouseButtonJustUp`,
  `GetMouseWheelForwardJustUp` and `GetMouseWheelBackwardJustUp` with no body, each after its JustDown.
  libGTASA has no body for any of them (`defsites.py`: Pad.h:633, 641, 650, 658, undefined). They're declared that way
  here too.

**Learned:**
- The body costs +2 (a 3-symbol in-class getter in place of a 1-symbol declaration), and each declaration +1. That's
  +6 net in the five fragile units that read Pad.h: Camera, ControllerConfig, Stats, Init_overlay and train.
- Swept with Android's eight body-less mouse declarations, from 0 to 8 of them in Pad.h's order (net +2 to +10). Camera.cpp kept all
  four functions only at net +6: 51a740 needs +6 or more, and 51b850 fails at +7 and up. The top-of-file map
  (count-windows.py) allowed 51b850 at +8..+15, so it also follows a symbol ahead of Pad.h.
- At +6, ControllerConfig's 52fe10 and Stats' 55a780 match too. That's the only point that fits, so Camera.cpp has
  no headroom left in Pad.h after this.

**Next:** #3051's operator* and #3053's ReduceVehicleDamage, and #3382's bodies, wait on what the maintainer decides
about the count (journal 2026-11-19-1947-cnt-what-the-count-is).
