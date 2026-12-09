# The heli's ProcessFlyingCarStuff

## Done

- `CHeli::ProcessFlyingCarStuff` (6c4e60, #277) is still a draft, with one difference fewer. The throttle test,
  `m_fThrottleControl > 0.0`, is against a double, as the original's `fcomp qword ptr [unk_859ef8]` is. That
  constant has an alias row.

## Left

- The 2 bytes in the dot product's dead values: the original pops them with `fxch st(1); fstp st(0)`, and cl with
  `fstp st(1)`, as in `CBirds::Render`. The draft's comment lists the 13 shapes that didn't change it.
