# 2026-11-09: CVehicleRecording::SaveOrRetrieveDataForThisFrame (#48)

**Done:** `SaveOrRetrieveDataForThisFrame` (45a610) matches. PC's has two things Android's doesn't: it returns at once
while `CReplay::Mode` is 1, and before advancing the running time it works out the step on its own and prints "That's a
really big step" when it's over 500. The test for the end of the buffer is the other way round from Android's, with
the looped and stop cases first.

**Left:** #48's drafts (`InterpolateInfoForCar`, `Load`, `StartPlaybackRecordedCar` and the others in `record.cpp`), as before.
