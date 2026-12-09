# 2026-11-30: Linux port: PC's EAX on OpenAL Soft's EFX, the radio's bass EQ, levels measured (lx21, #4455, #4631)

**Done** (all in `port/linux/audio/dsound_openal.cpp` and `port/linux/include/prerelease/dsound.h`; nothing in `src/`):

- **EAX as EFX (#4455).** A 3D buffer's `QueryInterface(IID_IKsPropertySet)` now gives a property set that takes the
  EAX 4.0 properties PC sets: `EAXCONTEXT_PRIMARYFXSLOTID` (FXSlot0, the only slot), FXSlot0's
  `EAXREVERB_ENVIRONMENT` and `EAXREVERB_ROOM`, and the source's `EAXSOURCE_ROOM`. FXSlot0 is one EFX auxiliary slot
  with an `AL_EFFECT_EAXREVERB`; an environment loads Creative's preset for it from OpenAL Soft's `efx-presets.h` (the
  26 EAX environments in eax.h's order) and, as in EAX, resets every parameter; Room is the reverb's gain in mB. 3D
  sources send to the slot at EAX's default Room 0; `EAXSOURCE_ROOM` is the send's gain (a low-pass filter with HF
  gain 1). So `InitialiseEAX` leaves `m_nDA8` at 1 and PC's own `UpdateReverbEnvironment`,
  `SetReverbAndDepth` and `UpdateEnvironmentWithSoundType` drive the reverb. `GTASA_PORT_EAX=0` behaves as a card
  without EAX. Only `EAXDirectSoundCreate8`'s device has it (not the movies' `DirectSoundCreate8`).
- **Why not AL_EXT_EAX:** OpenAL Soft 1.24.3 in nix exports no `EAXSet`/`EAXGet` (its EAX emulation is a Windows-only
  build option), so the port maps the four properties PC uses itself.
- **The radio's bass EQ (#4631).** `SetFX` takes DirectSound ParamEq effects on a `DSBCAPS_CTRLFX` 16-bit buffer
  while it isn't playing (`DSERR_INVALIDCALL` otherwise, as DirectSound), `GetObjectInPath` hands out an
  `IDirectSoundFXParamEq` per band, and `SetAllParameters` checks the DMO's ranges (so `InitialiseEQ`'s zeroed
  `BASS_EQ_NORMAL` bands are refused and the bands stay at the DMO's flat defaults, as on PC). The bands are cookbook
  peaking biquads run on the samples in the source's callback, on the dry path. EFX was not used for this: its
  equalizer has no peaking band under 200 Hz and EFX effects are sends beside the dry signal.
- `GTASA_PORT_TRACE` prints each EAX environment/Room and ParamEq change with its time since the device opened
  (the wave writer's time base).
- docs/linux-port.md: Audio section (EAX, bass EQ, measured levels), items 41 and 44, phase 3.

**Verified** (OpenAL Soft 1.24.3's wave writer, files in the scratchpad, no sound on the desktop; every game run in
bwrap with a private /dev and /run/udev, on a private Xvfb):

- A harness linking `dsound_openal.cpp` and making PC's calls in PC's order (InitialiseEAX's, then
  SetReverbAndDepth's and UpdateEnvironmentWithSoundType's) on a 20 ms noise burst from a 3D buffer:

  | environment, depth | after the burst +100 ms | +400 ms | falls 40 dB in | decay slope |
  |---|---|---|---|---|
  | `GTASA_PORT_EAX=0` | silent | silent | at once | |
  | NOREVERB (ROOM, -100) | silent | silent | at once | |
  | LIVINGROOM, -12 | -31 dB | -68 dB | 190 ms | 110 dB/s (preset decay 0.5 s: 120) |
  | ROOM, -20 | -20 dB | -67 dB | 210 ms | 135 dB/s (0.4 s: 150) |
  | HANGAR, -30 | -29 dB | -35 dB | 1070 ms | 5 dB/s (10.05 s: 6) |

- The same harness, `CAEStreamingChannel`'s calls on a 48000 Hz stereo noise buffer, level per band (dB):

  | | 40 Hz | 80 | 125 | 180 | 250 | 500 | 1 k | 4 k |
  |---|---|---|---|---|---|---|---|---|
  | normal (no EQ) | -45.6 | -42.2 | -40.2 | -38.8 | -37.5 | -34.8 | -31.7 | -26.3 |
  | BASS_EQ_BOOST × 1 | +3.2 | +4.3 | +4.0 | +3.2 | +2.3 | +0.9 | +0.3 | 0 |
  | BASS_EQ_CUT × 1 | -14.9 | -14.1 | -12.0 | -9.8 | -7.8 | -3.7 | -1.4 | -0.1 |

- In the game (`GTASA_PORT_PLAY=1`): `InitialiseEAX` sets environment 2/-1000 mB and the game goes on with EAX
  (state 1); then NOREVERB outdoors, **LIVINGROOM at -1200 mB from 5.5 s to 29.2 s** of the intro (an interior
  cutscene, zone through `GetReverbEnvironmentAndDepth`), NOREVERB again after. With 2D buffers muted (a scratch
  switch, not committed) the end of that interior shows the reverb's tail after the last 3D sound (-86, -174 dB ...
  over the next seconds) where `GTASA_PORT_EAX=0` is silent at once. The game's
  3D sounds later in the run (outdoors, wave time 111-161 s) all reach the reverb: with the environment forced to
  LIVINGROOM -1200 mB and the 3D sources' dry path cut (scratch switches, not committed), the reverb's return alone
  is -74 to -41 dB per second where the dry sounds are -38 to -21 dB; with `GTASA_PORT_EAX=0` there's no send.
- The radio's EQ in the game: two runs under gdb, the same intro; in one, at game time 14 s,
  `CAEAudioHardware::SetBassSetting(BASS_EQ_BOOST, 1.0)` is called (as `CAERadioTrackManager` does with the bass
  option on), which runs PC's `SetBassEQ` and `InitialiseEQ` on the cutscene's stream (`SetFX` and both bands taken at
  15.15 s). Before it (5-14 s) the two waves' bands are equal to 0.1 dB; after it (16-28 s) the boosted run is
  +4.8 dB at 40 Hz, +4.6 at 80, +3.8 at 125, +3.0 at 180, +2.0 at 250, +0.5 at 500 and 0 from 1 kHz up.
- Levels and panning (#4631's second part), harness with the game's listener (`InitialisePrimaryBuffer`): a 2D
  buffer at 0 mB is unity; a 3D buffer at 0 mB ahead is -5 dB per channel, 90° right -0.8 dB right / -15.3 dB left,
  behind -8 dB; `+x` is the right channel. Not compared with Windows: wine's dsound isn't Windows', so that is #4651.

Matching gates (nothing in `src/` changed): see the PR.

**Left:** #4651 (3D levels and panning against Windows' DirectSound, needs a Windows machine). On PC the reverb was
heard only with an EAX card on the hardware 3D path; the port gives it on the software path's 48 channels, as such a
card would (documented).
