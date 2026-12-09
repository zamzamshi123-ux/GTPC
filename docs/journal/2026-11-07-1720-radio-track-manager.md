# 2026-11-07: CAERadioTrackManager

**Done:** 24 of `CAERadioTrackManager`'s functions match (#128), from Android's `AERadioTrackManager.cpp`, in a new
`src/Game/Audio/AERadioTrackManager.cpp`. `ChooseIdentIndex` (`4e94c0`) is a draft. `tVehicleAudioSettings` and its
`RadioType` enum are declared in `AEVehicleAudioEntity.h`. Its layout is Android's, and it fits the `BassSetting` (0x86)
and `RadioType` (0x9b) fields already declared in `CAEVehicleAudioEntity`. CClock's `daysInMonth` asm label is now
`_ZN6CClock11daysInMonthE`, so `try-func` sees it as the same thing as `CClock::daysInMonth`.

**Learned:** PC differs from Android in these ways:
- `RetuneRadio` only takes the MP3 player when the user track player has tracks. That count is the `UInt16` at
  `b6b976`, in the asm's `userTracksStuff`.
- `ChooseIdentIndex`, `ChooseAdvertIndex` and `ChooseMusicTrackIndex` have no cap on their retries and no
  removed-track test.
- `IsVehicleRadioActive` tests `AE_RADIO`, then `AE_RADIO_ES`, then `AE_RADIO_OFF`.
- `StartRadio(Int8, ...)` clamps the station with `>= NUM_RADIO_STATIONS`. It tests the status with an `||` chain,
  not a switch.
- `StartRadio(tVehicleAudioSettings *)` returns at once while `CReplay::Mode` is 1. Its retune test checks `RS_OFF`
  before `RS_POLICE_BAND`.
- `Reset` sets `m_bUseRadioAutoRetune` to true where Android reads it from `MobileSettings`. It also zeroes
  `PlayingTrackMusicTrackIndex` before `PreviousTrackType`.

`ChooseIdentIndex` doesn't match. The original reads the tables through `Station * 8` every time round the loop. cl
hoists both addresses out of the loop.

**Next:** the rest of #128. The DJ banter choosers need the radio track tables and Android's track enum declared.
`Service`, `QueueUpTracksForStation` and `CheckForTrackConcatenation` are the big ones.
