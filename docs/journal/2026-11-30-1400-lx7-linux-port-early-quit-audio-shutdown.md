# 2026-11-30: Linux port: an early quit no longer crashes in CAudioEngine::Shutdown (lx7, #4563)

**Done:**

- `port/linux/platform/osw_linux.cpp` calls `AudioEngine.Shutdown()` only once the game state is past `GS_INIT_ONCE`,
  that is once `CGame::InitialiseCoreDataAfterRW` has run `CAudioEngine::Initialise`. Port code only: nothing in `src/`
  changes, and the matching builds compile the same.
- Verified headless (`GTASA_HEADLESS_FRAMES`) with phase 1's scratchpad toolchain file: quits at 1, 50, 200, 600, 700,
  800, 900, 1,000, 1,500 and 3,000 frames all exit 0, as do `GTASA_PORT_PLAY` runs of 200 and 3,000 frames (the latter
  in `GS_PLAYING_GAME`). Before, 50, 200 and 600 crashed with signal 11 in `GS_INIT_LOGO_MPEG`.

**Learned:**

- The crash is the game's own, not the port's stubs. WinMain (osw.cpp) shuts the audio engine down whatever the state.
  `CAudioEngine::Shutdown` reports two frontend events (`RADIO_RETUNE_STOP_PAUSED`, `RADIO_RETUNE_STOP`), and
  `CAEFrontendAudioEntity::AddAudioEvent` reads `CAEAudioEntity::m_pAudioEventVolumes[AudioEvent]` before its switch
  (the original at 0x4dd59d: `mov ecx, ds:0xbd00f8; movsx edx, byte [ecx+eax]`). The table is allocated only in
  `CAudioEngine::Initialise`, so a quit during the start-up splash or movies reads through NULL. On PC that would be
  closing the window before the loading screen.
- The headless window layer needs about 700 frames to get through the start-up states, which is why runs of 1,000 and
  more never showed it.
