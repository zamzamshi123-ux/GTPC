# 2026-12-04: (num6) AEPedSpeechAudioEntity.cpp's and AEAudioHardwarePC.cpp's numbers (#4452)

## Done

- Android's names (AEMP3TrackLoader.h) in AETrackLoader.h: `MAX_TRACK_BEATS`, `MAX_TRACK_STREAMS`,
  `STREAM_PACK_BASENAME_SIZE`, for tTrackHeader's and tStreamPackFile's sizes and the beat window's bound.
- The EAX 4.0 SDK's names (eax.h, already included) in InitialiseEAX and the constructor: `EAXCONTEXT_PRIMARYFXSLOTID`,
  `EAXREVERB_ENVIRONMENT`, `EAXREVERB_ROOM`, `EAX_ENVIRONMENT_ROOM`, `EAXREVERB_DEFAULTROOM`, `EAXREVERB_MINROOM`, and
  `sizeof` for the two 4-byte properties.
- AEAudioHardware.h's `AE_NUM_PHYSICAL_CHANNELS` for the hardware channel clamp and the channel test.
- Invented, marked "real name unknown": IOPAudioRPC.h's `BEAT_WINDOW_HALF`/`BEAT_WINDOW_SIZE` (GetBeatInfo's window,
  also script10.cpp's COMMAND_GET_BEAT_PROXIMITY), ModelToVoice.h's `NUM_SPECIAL_PED_VOICES` and
  `SPECIAL_PED_VOICE_NAME_LENGTH`, AEPedSpeechAudioEntity.h's `PED_SPEECH_MAX_PHRASE_TRIES`,
  `PED_SPEECH_NUM_PAIN_CONTEXTS` (CONTEXT_GLOBAL_PAIN_COUGH to _END, an enum the header doesn't include) and
  `PED_SPEECH_MAX_DIST_SQR`; the existing `PED_SPEECH_PHRASE_MEMORY_SIZE` for the phrase memory's 150 and 149.
- A comment after the includes of each .cpp for what stays bare (random ranges, busy tests, wave formats, dB
  conversions, the compressor's scale, channel counts).

## Decided

- `#define`s and existing names only, no new includes. Same bytes.
- script10.cpp's `+ 9` is written `+ (BEAT_WINDOW_HALF - 1)`, bracketed, so the constant is the same single 9.

`tools/bare-literals.py --per-file`: AEPedSpeechAudioEntity.cpp 51 → 39, AEAudioHardwarePC.cpp 48 → 30,
script10.cpp 39 → 32.
