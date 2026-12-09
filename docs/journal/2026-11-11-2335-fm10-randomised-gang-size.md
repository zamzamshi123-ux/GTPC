# fm10: ComputeRandomisedGangSize through CGeneral (#849)

## Done

- `CPedGroupPlacer::ComputeRandomisedGangSize` returns `CGeneral::GetRandomNumberInRange(ms_minGangSize,
  ms_maxGangSize)` as Android has it, and the made-up `CPedGroupPlacer::RandomInRange` goes from PedGroup.h. General.h's
  int32 overload has had Android's add since #40, so the helper's only reason is gone:
  `CPopulation::PlaceMallPedsAsStationaryGroup` (613cd0) matches with it. Closes #849.
- Taking the helper out of PedGroup.h flips two padded files' functions: EventHandler.cpp's
  `CEventHandler::ComputePedThreatResponse` (4c19a0, #1157's pad, 4 bytes at file offsets 0xc1bd4 to 0xc1bda) and
  PedGroup.cpp's 5f7800 (#1602's pad, 9 bytes at 0x1f7867 to 0x1f7870). Those 13 are the only bytes that differ from
  main's matching exe. The pads aren't re-tuned here.

## Learned

- The same as docs/symptoms/2026-11-11-2331-a-workaround-that-waited-on-a-header-can-go-once-the-header-has-it.md.
