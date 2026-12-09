# CVehicle::ProcessBoatControl is a draft, 62 bytes off

Vehicle.cpp's `ProcessBoatControl` (#22, 6dbce0, 5200 bytes), translated from Android's. Its frame, every branch and
every call are the original's; what's left is scheduling in three places, listed in the draft's comment. Where this
build differs from Android's: `bBoatInWater` is set in each branch, not at its declaration (the original has no store
at the top, and stores it right after `bIsInWater`); the cosine is of the negated angle as well, as the original shares
the `fchs` between `fsin` and `fcos`; both `MIN`s are `if (a > b) a = b;` (a `MIN` either way round gives the wrong
`test ah`); `bDoRudderSteering` starts false and is set true where the throttle is below 0.5 or not used, which is the
original's `xor bl, bl` then `mov bl, 1`; the rudder's sign flip is a multiply by `fMinusOne`; the steering's
`-ABS(m_fSteerAngle)` is `-1.0f * ABS(...)`, for the same reason; the wave's `DotProduct` takes the speed first, and
`MAX(0.01f, ts)` and the `vecForward.z < 0` tests are written to compare in the original's order.

The eight seaplane tweaks are `static const float`s at 871dbc-871dd8 in Android's order, and their alias rows were
written by hand (`--draft` doesn't). The includes the draft needs (Boat.h, Floater.h, WaterLevel.h) are inside its
`#ifdef NONMATCHING`, so the matching build's declarations don't change.

Tried without effect on the three spots: both orders of the Skimmer's `DotProduct`, with and without its local and with
`bBoatInWater = false` before or after it; five orders and groupings of the sideways drag's factors (all brackets put
the frame out); a named local, no local, or `+=` for the turn resistance's offset. Next would be the locals around
those spots, as for `FindSplinePathPositionVector`.
