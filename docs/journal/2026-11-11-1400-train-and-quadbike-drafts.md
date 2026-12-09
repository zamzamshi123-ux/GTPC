# Two vehicle drafts: the train's station speed and the quad's mouse

## Done

- `CTrain::FindMaximumSpeedToStopAtStations` (6f5ba0, #284) matches. Its draft kept `MinDistToStation` in
  `pMaxSpeed`'s home; set ahead of the store through `pMaxSpeed` it gets the slot of its own the original gives it.
- `CQuadBike::ProcessControlInputs` (6ce020, #280) matches with the mouse read through `CPad::GetAmountMouseMoved()`,
  which #1207 found for `CBike`'s; the draft predated that and read `NewMouseControllerState` directly.

## Learned

- Whether a local shares a dead argument's slot follows the order of the source, not the original's schedule: the new
  symptom file has it.

## Tried and left

- `CTrain::FindCoorsFromPositionOnTrack` (6f59e0): the result straight into `*pCoors`, built in steps, through `/=`
  or a reciprocal product all stay 147 bytes off (the z's slot and where `pCoors` is loaded).
- In Weapon.cpp, `FireInstantHitFromCar`'s one swapped sum (accessor and named-temporary forms of both operands, and of
  the earlier branches' box reads), `FireSniper`'s dead `bFiredByPlayer` (empty uses of it after the camera test),
  `DoDoomAiming`'s matrix slots (bIgnore moved or dropped) and `CWeaponInfo::GetSkillStatIndex`'s default (a switch of
  all the types, returns in each case, the index initialised from the type) didn't move.
- `BreakObject_c::SetBreakInfo`'s swapped base and index: `j[m_groups]` and `(m_groups + j)->` give the same bytes.
