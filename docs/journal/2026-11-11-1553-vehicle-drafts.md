# 2026-11-11: Vehicle.cpp's drafts

## Done

- Matched `CVehicle::HeightAboveCeiling` (6d2600), `CVehicle::DoBoatSplashes` (6dd130) and
  `CVehicle::BladeColSectorList` (6daf00), three of #22's sixteen drafts. The last two carry FAKEMATCH #1691.
- Closer drafts: `ProcessWheel` (6d6c00) 1566 bytes off to 8, `ProcessBoatControl` (6dbce0) 62 to 33,
  `UpdateTractorLink` (6e0050) now inlines `CTrailer::NoSupportRequired` without flags (12 bytes off).
- `CTrailer::NoSupportRequired` is written as an if in Trailer.h; only Vehicle.cpp uses it, and its out-of-line copy
  (6d0af0) compares the same.
- 6d56a0 (`nullsub_430`, a bare `ret 18h`) stays in asm: nothing refers to it and no Android function fits it.

## Learned

- Four symptom files: a flag set where the original sets it (BladeColSectorList, ProcessWheel's bDriving), how an if is
  written moves inline weights, an else-if chain placing a shared return, and a product chain in the original's order.
- The redundant-parentheses search (#1706) helped two drafts here (ProcessWheel, ProcessBoatControl) and none of the
  other nine.

## Next

- UpdateTrailerLink (2 instructions: the original keeps CMaths::Max's result on the x87 stack across the compare),
  AddWheelDirtAndWater (4 bytes), AddReplacementUpgrade and ProcessBikeWheel (5 bytes) and UpdateTractorLink are
  scheduling differences around a call's arguments that no statement form tried moved.
- FlyingControl, DoVehicleLights, FireHeatSeakingMissile, DoHeadLightBeam, DoSunGlare and AddSingleWheelParticles
  weren't changed.
