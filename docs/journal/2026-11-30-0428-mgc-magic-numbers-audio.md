# 2026-11-30: (mgc) magic numbers: audio (#4493, part of #4452)

## Done

- `Audio/AEBasicDefinitions.h`, which every audio header reads, gains:
  - `AE_VOLUME_SILENT` (-100 dB), now at 102 sites in 19 units;
  - `AE_SEMITONES_DOWN_4` to `AE_SEMITONES_UP_5`, the whole-semitone frequency ratios 2^(n/12), at 150 sites,
    most of them in the sounds' tables;
  - `AE_NO_AUDIO_POSITION`, the mission audio slots' "no position", at 27 coordinates.
- The audio events that were still numbers now use GameAudioEvents.h's names:
  - AEFireAudioEntity's hydrant, flare, teargas and heli dust, with GameAudioEvents.h now included;
  - AEScriptAudioEntity's shutter-door stop (`AUDIO_EVENT_GARAGE_DOOR_OPENED`);
  - AEVehicleAudioEntity's rain hit (`AUDIO_EVENT_RAIN_COLLISION`);
  - Trailer's detach and Automobile's bonnet flubber.

## Learned

- Bank, slot and sound ids were already enums, from #3108, and so were the SOUND_* flags and the stream states
  (Android's names). What was left were values.
- AEStaticChannel_PC.cpp reads no audio header that has AEBasicDefinitions.h, so its one `-100.0f` stays rather than
  gain an include.
- The shorter-precision ratios (`1.18921f`, `1.25992f`, `0.94387f`, `1.41421f`) are other floats than the exact ones,
  so they keep their literals.
