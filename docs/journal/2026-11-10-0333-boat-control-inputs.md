# CBoat::ProcessControlInputs (#283)

**Done:** `CBoat::ProcessControlInputs` (`6f0a10`) matches. The pedals are Android's; the steering is PC's, with the
mouse branch `CAutomobile::ProcessControlInputs` already has, in place of Android's `GetNewSteeringAmt`. Its three
constants sit after `BOAT_STEER_SMOOTH_RATE` in .rdata (`872190` to `872198`: -0.0035, 0.5 and 0.985), as statics of
the file. The steering angle goes with fSteer's square, kept with its sign, as CBike's does, and
`fSteer >= 0.0f ? f * f : -(f * f)` is the order that matches. Android's `if (CtrlNum < 3) nPadNum = CtrlNum; else
nPadNum = 3;` branches twice; the original stores `CtrlNum` and then overwrites it when it's over 3.

**Next:** ProcessControl (`6f1770`) and the `sub_6F2C00` group are still free.
