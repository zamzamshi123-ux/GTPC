# 2026-11-09: Four CVehicleRecording drafts as equivalent (#48)

**Done:** `ShutDown`, `RemoveAllRecordingsThatArentUsed`, `Load` and `StartPlaybackRecordedCar` are recorded with
`--equivalent`. They were drafts differing only in loop padding, junk after the `ret` or a swapped base and index, in
functions the crack moved. Source unchanged but for leaving `NONMATCHING`.

**Left:** the other drafts of #48 (three loops the original unrolls 16 times, `RegisterRecordingFile`'s store order,
`InterpolateInfoForCar`'s multiply order) are as before.
