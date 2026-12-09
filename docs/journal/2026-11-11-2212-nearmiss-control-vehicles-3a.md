# Near-miss drafts, Control and Vehicles (0.80 to 0.90)

## Done

- `cHandlingDataMgr::FindExactWord` (6f4f30) matches with its final test as `!bFound`.
- `CPickups::CreatePickupCoorsCloseToCoors` (458a80) matches with brackets round its two lone `Magnitude()` calls
  (FAKEMATCH #1831), a doubled bracket round the scale factor and one round `1.5f * Sin(...)`.
- `ProcessCommands2500To2599` (47a760): converting the blue int in its own statement (a1_1's lead) takes it from 93
  bytes to 48; what's left is the 4-byte smaller frame.
- `RenderBoatWakes` (6ed9a0): the first points' fade is `alpha * n / 3.0f` as the original orders it; still 31
  instructions (dirA kept on the x87 stack).

## Left

- `RemoveFromResourceManager` (470510) and `ReadStreamedScriptData` (470750): VC10 gives Steam's bytes (certain), and
  cl 13 differs only in SecuROM's rewritten head; `--equivalent`/`--dual` can't take those sequences yet (tools).
- `PickZoneToAttack` (443b00), `AddWaterLevelTriangle` (6e7d40), `UpdateCarOnRails` (436540),
  `MakeTyresMuddySectorList` (6ae0d0), `RenderWakeSegment` (6ea260), `ProcessCommands1200To1299` (48b590): none
  reacts to valued-locals probes, parentheses or the variants listed in their comments and the PR.

## Learned

- See the two symptom files of 2026-11-11-2211/2212.
- Wobble sums in UpdateCarOnRails: writing the y sum as `Link + Seed` doesn't stop cl merging it with the x sum.
