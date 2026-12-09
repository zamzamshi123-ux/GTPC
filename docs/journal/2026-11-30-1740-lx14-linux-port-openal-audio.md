# 2026-11-30: Linux port: sound through OpenAL, PC's audio device units on a DirectSound subset (lx14, #4454)

**Done:**

- PC's five audio device units (`AEAudioHardwarePC`, `AEAudioChannel`, `AEStaticChannel_PC`, `AEStreamingChannel`,
  `AESmoothFadeThread`) are compiled as they are in the Linux port. `port/linux/include/prerelease/dsound.h` now
  declares the DirectSound 8 interfaces they call (IDirectSound8, IDirectSoundBuffer8, the 3D listener and buffer,
  IKsPropertySet, the ParamEq), and the new `port/linux/audio/dsound_openal.cpp` implements them on OpenAL Soft: a
  secondary buffer is a source playing an `AL_SOFT_callback_buffer` that reads the buffer's memory at its play cursor,
  so `Lock`, `GetCurrentPosition`, `SetCurrentPosition`, looping and `Stop` (a pause) keep DirectSound's meaning and
  the streaming channel's two 0x60000-byte slots, play times and track states are PC's. `EAXDirectSoundCreate8` opens
  a 48000 Hz device (the primary buffer's format), basic stereo panning, no HRTF, listener gain 1; volumes in mB are
  `10^(mB/2000)`, the frequency is the pitch over the buffer's rate, z changes sign, the zero roll-off is `AL_NONE`.
  `GetCaps` reports no free hardware 3D buffers, so `Initialise` takes PC's software path: 48 channels, 30/28 ms fades.
- `GTASA_PORT_AUDIO` (`auto`/`openal`/`null`): with OpenAL (pkg-config `openal>=1.21`) the five units leave the
  platform units (`GTASA_AUDIO_DEVICE_UNITS` in `platform-units.cmake`); without it `stubs/audio_null.cpp` stays.
  `CUserTracksStuff`'s stub moved to `stubs/usertracks_null.cpp`, used by both (#4460).
- What running PC's audio units on Linux brought out, all port-side:
  - `CAESmoothFadeThread::SmoothFadeProc` is cdecl, cast to `LPTHREAD_START_ROUTINE`; `win32.cpp` called it as stdcall,
    so its return went astray when the thread ended (signal 11 at quit). `ThreadMain` now keeps the stack pointer
    across the call (and aligns it), so either convention returns.
  - `AEVorbisDecoder.cpp`'s `vorbisCloseCB` ends without a return (the original returns what `Close` leaves in eax).
    Clang's C++ took the end as unreachable and ran on into `vorbisSeekCB`, so libvorbisfile's `ov_clear` crashed in
    `CAEDataStream::Seek` on the first track change. The port builds with clang's `-fno-strict-return`.
  - `CAEMP3BankLoader`'s constructor and destructor are aliases of CAEBankLoader's in the matching build
    (config/aliases/Game/Audio/AEAudioHardwarePC.csv): `platform/aliases.cpp` defines them empty.
  - `CoInitialize` (COM's start-up, which the units call) is a no-op in `win32.cpp`; eax.h's `<dsound.h>` is the
    stand-in.
- Nothing in `src/` changed. docs/linux-port.md: a new [Audio] section, the dsound.h exception in the C dialect, items
  40-44 and phase 3 updated.

**Not Android's channel classes, and why.** The issue and the plan said to bring in Android's `OALManagement` and its
OpenAL channel classes with PC's numbers. Android's classes are PC's rewritten for Android's data (MP3 banks with
`OALBuffer`s, a 22050 Hz mono stream, its own play-time formula), so taking them would have meant putting PC's rates,
loop copies, stream slots and play times back into each by hand; keeping PC's units and putting OpenAL under their
DirectSound calls gives PC's behaviour by construction with no copy of game code. Android's part kept is its mapping
(`AESmoothFadeThread.h` already names `IDirectSoundBuffer` as where Android has `OALSource`): one source per sound,
decibels as gain. Raised in the PR for a ruling.

**Verified** on Xvfb (Mesa llvmpipe), windowed, OpenAL Soft 1.24.3's wave writer (`ALSOFT_DRIVERS=wave`, a file in the
scratchpad; no sound on the desktop), `GTASA_PORT_PLAY=1`:

- 140 s run: exit 0, sound from 6 s on, -17 to -41 dB RMS each second (a 1-2 s gap between the cutscenes).
- gdb `dprintf`s on the track calls: the ambience track 174, then `CUTSCENE PROLOG1` with track 706 (started at game
  time 5.5 s, stopped 27.8 s), `CUTSCENE PROLOG3` with track 708: the intro's cutscenes advance on the stream's play
  time. With the 3D buffers muted (a debug switch, not committed) the stream alone gives the same -17 to -40 dB: the
  cutscenes' speech and music. 3D sounds get audible volumes later in the run (365 sounds played in 140 s).
- The front end: 40 s, exit 0 after SIGTERM (before the thread fix: signal 11).
- The null build (`-DGTASA_PORT_AUDIO=null -DGTASA_PORT_RENDERER=null -DGTASA_PORT_WINDOW=headless`): builds, 3,000
  frames into the game exit 0.
- compile-report (clang 21): 435 of 471 units, the 427 port units all; the five audio units compile (they are
  counted with the platform units, as the list still names them for the null build).

Matching gates (nothing in `src/` changed): see the PR.

**Left:** EAX as EFX (#4455); the radio's bass boost (`SetFX`'s ParamEq) on EFX and the loudness against the Windows build
(item 41) with a check of the 3D panning (#4631); with no OpenAL device the game stops loading as PC does without
DirectSound.
