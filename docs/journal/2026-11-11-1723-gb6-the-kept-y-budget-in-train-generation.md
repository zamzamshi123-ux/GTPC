# gb6: what decides the SF loop's kept y in DoTrainGenerationAndRemoval, and two drafts looked at

## Done

- `CTrain::DoTrainGenerationAndRemoval` (6f7900, #284) stays a draft at 76 bytes. Following gb5's lead, about 85
  scratch compiles of the draft preprocessed with `/EP` (so a change anywhere in the function, or in an inline in the
  headers, takes one compile and the x87 form of all eight distances can be read off the listing). Written up in
  `docs/symptoms/2026-11-11-1723-a-squares-kept-operand-is-a-function-wide-budget-spent-in-source-order.md`.
- `CProjectileInfo::Update` (738b20, #329): five forms of the loop's pointer, 322 to 326 instructions off from 326.
  Released.
- `CCollision::ProcessColModels` (4185c0) and `CVehicle::ProcessBoatControl` (6dbce0) were claimed by zsrv minutes
  before, so not touched.

## Learned

- The kept-or-popped form of a stored 2D distance isn't decided at the site, nor by the code next to it, nor by
  weights: each site gets the kept form while a function-wide allowance lasts, spent in source order. One dead
  `(a - b).x` as the first statement pops the next-to-last site, two pop the last three; code after a site never
  changes it. The station loop's square root spends it and its temporaries don't; the wagon loop's
  distance spends it too (only tried taken out whole).
- A two-loop test written from scratch didn't reproduce the kept form at all (both loops pop): it takes the rest of
  the function to show it, so the preprocessed draft was the better test bed.

## Next

- Something before the SF loop is written in the original in a way that doesn't spend the allowance and gives the same
  bytes. None of the forms in the symptom's table does, nor the wagon's camera position in a local, its Dist declared
  outside the loop or compared in place; the station's and wagon's distances are where removing a
  site helps, so other spellings of those two are what to try next.
- The same kind of difference in `CVehicle::UpdateTrailerLink` (6dfc50) and `CAutomobile::PlaceOnRoadProperly`
  (6af420) wasn't tried, as nothing here gave the original's form to carry over.
