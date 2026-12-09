# 2026-12-04: (num1) the audio engine's slot and list sizes named (#4452)

The second area of the leftover pass on #4452 (inventory on the issue).

## Done

Each size is named in the header that declares its array, and the loops, rings and tests over it use the name:

- `AEAudioHardware.h`: `AE_NUM_PHYSICAL_CHANNELS` (PC's 64; Android has 30). `IOPAudioRPC.h`:
  `AE_NUM_VIRTUAL_CHANNELS` (300), one for each of CAESoundManager's virtual sounds; `AESoundManager.h`'s own list
  uses Android's `MAX_VIRTUAL_SOUNDS`, which IOPAudioRPC.h can't reach.
- `AEBankLoader.h`: `BANK_MAX_REQUESTS` (50), the bank loader's request ring. `AEAudioUtility.h`:
  `AE_LOG_LOOKUP_SIZE` (50).
- `AERadioTrackManager.h`: `RADIO_NUM_LINED_UP_TRACKS` (5) and `RADIO_NUM_TRACKED_TRACKS` (3); the [14]s are
  `NUM_RADIO_STATIONS` where the file includes RadioStations.h, and keep a comment in the header, which doesn't.
- `AEPedSpeechAudioEntity.h`: `PED_SPEECH_NUM_SLOTS` (6), `PED_SPEECH_NUM_PED_SLOTS` and `PED_SPEECH_PLAYER_SLOT` (the
  peds share the first five slots, the player has the sixth), `PED_SPEECH_PHRASE_MEMORY_SIZE` (150),
  `PED_CONVERSATION_MAX_LENGTH` (4). `PC/ModelToVoice.h`: `SPEECH_LOOKUP_REPEAT_TIME`, gSpeechContextLookup's repeat
  time column (6).
- `AEVehicleAudioEntity.h`: `NUM_DUMMY_ENGINE_SLOTS` (10). `AEScriptAudioEntity.h`: `NUM_MISSION_AUDIO_SLOTS` (4).
  `AECollisionAudioEntity.h`: `COLLISION_SOUND_LIST_SIZE` (300, kept apart from the virtual channels: a list of its
  own).
- `AudioEngineInit_overlay.cpp`'s copies of the Initialise and StaticInitialise functions use them all.

All invented, marked `real name unknown`: Android's headers have the same literals.

## Decided

- `CAEAudioUtility::StaticInitialise`'s `49 - i` keeps its 49 with a comment (`AE_LOG_LOOKUP_SIZE - 1`, as Android
  writes it): spelled as a sum it would be two more literals.

## Next

- The other areas in #4452's inventory.
