# Near-miss drafts: Tasks and Audio (0.90-0.95)

## Done

- `CCarEnterExit::IsPathToDoorBlockedByVehicleCollisionModel` (651210, #256): Android's early return for model 577 fixes
  the radius load's base/index order.
- `CTaskComplexTrackEntity::CalcTargetPos` (65f780, #259): the final squared distance written out in parentheses orders
  the epilogue's pops and its two `fstp st(0)` as the original does.
- `CTaskComplexWalkRoundCar::ComputeRouteRoundSmallCar` (6544f0, #257): `normals[side] * ((-d) + 0.05f)`. The draft's
  bracketed call and loop local stay (FAKEMATCH #1784).
- `CAEVehicleAudioEntity::CancelVehicleEngineSound` (4f55c0, #137): Android's `fPlayProportion` local, clamped in its own
  statement; its two inlined copies still match.

## Learned

- See the three symptom files of this time: a bracketed negation plus a constant, a clamp on a local in its own
  statement, and two spellings of MIN stopping a clamp's jump threading.
- `CTaskComplexFollowPointRoute::CalcGoToTaskType`'s original has `lea edi, [edi + edx + 4]` where the node route's has
  `[edx + edi + 4]` for the same Android text, so the PC sources differ there.

## Left

- 66ebe0 (1 byte), 6946f0 (2), 4e50e0 (3), 68b7e0 (7), 63a690 (137, block layout), 6772e0 (tail merge), 4e2ee0
  (clamps), 670e20 (`this` register), 630600 and 63e990 (register allocation), 4e6550 (late pushes) and 6859a0: each
  draft's comment lists what was tried.
