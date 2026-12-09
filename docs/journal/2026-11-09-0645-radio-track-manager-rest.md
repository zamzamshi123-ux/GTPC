# 2026-11-09: AERadioTrackManager.cpp's remaining functions (#128)

**Done:** matched 16 of the 21 functions left in asm after #1006: `CheckForMissionStatsChanges`, `ChooseTalkRadioShow`,
`ChooseDJBanterIndexFromList`, `AddIdentIndexToHistory`, `AddAdvertIndexToHistory`, `AddDJBanterIndexToHistory`
(sub_4e9720/4e9760/4e97b0), `StopRadio`, `DisplayRadioStationName`, `UpdateRadioVolumes`, `QueueUpTracksForStation`,
`CheckForTrackConcatenation`, `TrackRadioStation` (sub_4eac30), `ChooseTracksForStation`, `CheckForStationRetune`,
`CheckForStationRetuneDuringPause` (sub_4eb890) and `Service`. `ChooseDJBanterIndex` is a new draft and
`ChooseIdentIndex` stays one. The three unreferenced stubs at 4ebf30-4ebf50 stay in asm.

**Learned:**
- PC's radio differs from Android's in many places: user tracks on the MP3 station (`userTracksStuff`, 4f3250 picks the
  next one, 4f3330 gives the play mode) with a skip button in `Service`, a play-mode check in `CheckForTrackConcatenation`,
  no `IsRemovedTrack`/retry caps, integer maths in `TrackRadioStation`, the replay test in `DisplayRadioStationName` and
  `CheckForStationRetune`, a sunny DJ banter whose hours (`>= 8 && < 6`) can never be true, and the MP3 station turning
  the radio off when there are no user tracks. `CheckForMissionStatsChanges` is a member here (Service passes `this`).
- The data label `gRadioDJBanterBC` (8c8cb0) is really `gRadioDJBanterGN`: the tables at 8c8b90-8c8fb0 are Android's
  BB, BC, BO, GN, NW, TE, TM, TN, WR, WS, WF and Idents in that order. Renamed it in asm.
- `CCamera::m_CameraAverageSpeed` is at 0x124 (`CheckForStationRetune`).
- Symptoms: a literal argument decides an inline, a case 0 that needs a dead store, and early exits that return the
  variable.

**Next:** `ChooseDJBanterIndex` (registers: the original keeps DJBanterIndex in esi until the 0.6 test and the hours in
bl) and `ChooseIdentIndex` (cl hoists the table addresses) are the drafts left.
