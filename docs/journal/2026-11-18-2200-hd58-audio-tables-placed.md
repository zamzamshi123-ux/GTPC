# 2026-11-18: hd58, the audio tables of `.data` from source (#2746)

**Done:** the audio units' own `.data` sections are defined with the original's bytes and placed by `data-rows.py data`
(and the radio tables by hand, as AERadioTrackManager.cpp's section was placed already and now starts earlier):

- AEPedSpeechAudioEntity.cpp: the speech tables (Gen/Emg/Ply/Gng/Gfd/Pain, ModelToVoice's, the speech contexts) were
  already the original's bytes and order. What kept the section from being found were 13 floats the source only
  declared (`extern`): 8 between `gSpeechContextLookup` and `aAudioPedTypeNames` (8c80e8 to 8c8104) and
  `unk_8c8120[5]` after it. Defined there, the whole section (0x19a8c bytes, 8ae6a8 to 8c8134) is the original's.
- AERadioTrackManager.cpp: Android's RadioLookup.h is PC's byte for byte (2,162 values checked against the asm), and so
  are its talk show lengths and the restricted adverts and news lookups (13 rows, the last zeros). They were `extern`.
- AEPedAudioEntity.cpp: the tuning values in the original's order, with the five nothing reads (8ae678, 8ae684,
  8ae688, 8ae694, 8ae698).
- AEVehicleAudioEntity.cpp: 22 values nothing reads (Android has nothing at those lines) as placeholders, and the
  wheel skid factors moved up to where the original's `.data` has them (after `AE_SPLASH_REPEAT_TIME`). The 0x1b4 zero
  bytes after the section (8cc0c4 to 8cc278) stay asm: nothing of the file gives them.
- AEWeatherAudioEntity.cpp: the thunder variations and the two rain statics after the wind's values, and 8cc2c8 (1.0,
  nothing reads it).
- AEWaterCannonAudioEntity.cpp's nine values and AEAudioChannel.cpp's `unk_8ac198[48]` (they were `extern`).

`asm/data` went from 0x2b83a bytes in 119 files to 0xeb50 in 113 (data-coverage.py: unnamed left 0x22d0b to 0x8ccc,
named 0x41dd to 0x335a). check-relocation.py: 0 bytes unexplained.

**Learned:**
- hd43's "the audio tables have sources but other bytes" was the extern floats: everything a section's symbols are
  sent to has to agree on its start, and the 13 undefined ones put `aAudioPedTypeNames` 0x20 early.
- The asm has `dd offset sub_850080` and `dd offset loc_51ffff` inside `gPainLookup` and `gSpeechContextLookup`: IDA
  took pairs of shorts for pointers. The bytes are the same.
- A static nothing reads is still emitted by cl 13 (`/O2`), so the original's unused tuning values can be defined.

**Next:** the rest of `.data` (ModelIndices.cpp's indices, cheat.cpp's hash keys, TaskCarUtils.cpp's two sections).
