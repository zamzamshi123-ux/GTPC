# The trailer's ProcessAI

## Done

- `CTrailer::ProcessAI` (6cf590, #281) matches. It was a draft, and only the steering call was off.
- `__real@40490fdb` has an alias row (`_Pi`).

## Learned

- Android passes `fHeadingDiff - fThisHeading` straight to `SetSteerAngle`. Put the difference in a local first,
  `float fSteer = ...`, and cl gives the original's `fstp st(0)` before `pop ebx`. Passed straight in, the order is
  the other way round.

## Left

- `SetTowLink` (6cfdf0) is still a draft. The original keeps its first `return false` in line, right after the status
  tests, and the later failures jump back to it. cl merges them into a later copy. The draft's comment lists what was
  tried. Separate early returns for the hitch and bar tests come closest, at 248 bytes off.
- `SetupSuspensionLines` isn't started.
