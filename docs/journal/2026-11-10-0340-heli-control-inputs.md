# CHeli::ProcessControlInputs (#277)

**Done:** `CHeli::ProcessControlInputs` (`6c4830`) matches, reversed from the binary with Android's names. Android
reads the keyboard through `CHID`; PC has the mouse flying `CPlane::ProcessControlInputs` has (the mouse's x turns
the roll the other way, and both come back to the middle by `Pow(0.98f, timestep)` below 0.5), sets pitch and roll
straight from the stick rather than smoothing them, and turns with the look buttons (`m_fYawControl = GetLookRight()`,
-1 for `GetLookLeft()`). The hover on the horn, the pedals, the speed limit when controls are off and the damaged spin
are Android's. Its three mouse constants (`871674` to `87167c`) are file statics after handlingMgr.h's.

The first test reads the pad through `CPad::GetPad(CtrlNum)` each time and the `else if` through the `pPad` local,
as the asm calls `GetPad` again in one and uses `ebp` in the other.

**Next:** SearchLightCone (`6c58e0`) and the drafts ProcessFlyingCarStuff and ProcessControl are still free.
