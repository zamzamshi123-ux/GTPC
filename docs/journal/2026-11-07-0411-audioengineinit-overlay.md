# 2026-11-07: AudioEngineInit_overlay

**Done:** #214, from Android's `Code/Audio/AudioEngineInit_overlay.cpp`, in `src/Game/Audio/AudioEngineInit_overlay.cpp`.
Twenty functions match:

- the radio, cutscene (`sub_5B9630`) and ambience (`sub_5B9660`) track managers' `Initialise`;
- `CAESoundManager::Initialise`;
- the `StaticInitialise`s of the audio utility, ped, ped speech, vehicle, explosion, weather, door, fire, water cannon
  (`nullsub_352`) and police scanner entities;
- the frontend, script and collision entities' `Initialise`.

Two functions filed under `FileLoader_overlay.cpp` (#152) match here too: `CAEAudioHardware::AllocateChannels`
(`sub_5b9340`), which Android defines in this file, and the `CAEPhysicallyPlayingSound` constructor (`dummy_5B9330`),
which `CAESoundManager::Initialise`'s `new[]` emits. `CAudioEngine::Initialise` is a draft.

**Learned:**

- PC's audio hardware has 64 channels, where Android has 30 (`m_ClientChannelAllocationList` at `0x90`).
  `AllocateChannels` only matches with the slot read into a local (FAKEMATCH #744).
- PC's `CAEAudioUtility::StaticInitialise` also starts the performance-counter timer. `CAESoundManager::Initialise`
  prints "Initialised SoundManager". `CAERadioTrackManager::Initialise` ends by setting `m_lastRadioMode` from a
  function at `4f3330`, which returns a byte of `FrontEndMenuManager`. That function's label was the IDA name
  `getUserTracksMode`, and is now the placeholder `sub_4F3330`. `CAudioEngine::Initialise` returns false if the radio
  doesn't initialise.
- `CAEAmbienceTrackManager::m_nHardwareClientHandle` is 4 bytes on PC. Its file still matches with it as an `int`.
- The asm's `wForceMood`, `wForceGangsterDialogue`, `wForceFatDialogue` and `wForceWellDressedDialogue` are
  `CAEPedSpeechAudioEntity`'s `s_nCJBasicMood`, `s_nCJGangBanging`, `s_nCJFat` and `s_nCJWellDressed`, so they were
  renamed.
- A partial `CAudioEngine` layout (a pad for `m_BeatInfo`, nothing after `m_PedlessSpeechAudioEntity`) made
  `CAEPoliceScannerAudioEntity::FinishedPlayingScannerDialogue` load two globals the other way round. `main`'s complete
  layout, which arrived in the meantime, doesn't, and that's what this uses. Why the partial one does is untested.
- The original's `new[]` calls in this file go to `_Znaj`, where other files' `new T[n]` go to `_Znwj`. With `<new>`
  included, cl calls `operator new[]` and `delete[]` (`??_U`, `??_V`). Without it, this file's `??2` would need aliasing
  to `_Znaj` while other files alias it to `_Znwj`, and the link took one of the two and stopped matching.

**Decided:** the rest of the issue's list (`CAnimGroup__*`, `sub_5B9F30` to `sub_5BA050`) isn't this file's code. These
are anim groups, decision makers and other neighbours' inlines, so they're left alone.

**Next:** `CAudioEngine::Initialise`, whose inlined `AllocateChannels` puts its found-a-slot block in another place.
#744 may be the same thing.
