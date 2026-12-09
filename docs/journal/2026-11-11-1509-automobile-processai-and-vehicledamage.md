# Automobile's ProcessAI and VehicleDamage

## Done

- `CAutomobile::ProcessAI` (6b4800, #273) matches. It was a draft 182 bytes off.
- `CAutomobile::VehicleDamage` (6a7650, #273) matches, with FAKEMATCH #1689. It was a draft one spot off
  (`and eax, 3; test al, al`).
- Tried and left as drafts, with what was tried added to their comments: `CAutomobile::ProcessControl` (6b1880, 22
  bytes: one copy's load scheduled earlier), `PlaceOnRoadProperly` (6af420, 50 bytes: HeightFound kept on the x87 stack
  for the rear wheels), `ProcessBuoyancy` (6a8c00, 75 bytes: stack slots), `CPed::MakeTyresMuddySectorList` (6ae0d0:
  `this` in edi through the loops), and `CBike::ProcessControl` (6b9250, stack slots and x terms). `PreRender` wasn't
  tried.

## Learned

- Ending a switch case with the function's `return false` in place of `break` decides which case keeps a tail two
  cases share (symptom file). The later case then jumps back into the earlier one, as the original does.
- `(uint8)(n = x & 3) == 0` with an int `n` is the only form found that keeps cl's int `and` before a byte test
  (symptom file). It changes the locals count, so the x-term swap needed pads.
- None of the drafts' other residuals moved with the locals-count probes (1 to 12 extra valued locals), with an
  if/return `CPlaceable::GetPosition()`, or with the forms listed in their comments.

## Next

- ProcessControl's hydraulic damping: what makes cl keep the sum's first component load after the other two stores.
- MakeTyresMuddySectorList: what gives `this` a register in the car and bike loops.
