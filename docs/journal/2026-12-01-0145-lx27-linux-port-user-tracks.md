# 2026-12-01: Linux port: user tracks through FFmpeg, PC's own player and scan (lx27, #4460)

**Done:**

- PC's `AEUserRadioTrackManager.cpp` is compiled as it is in the Linux port when pkg-config finds FFmpeg
  (`GTASA_PORT_USERTRACKS`: `auto`/`ffmpeg`/`null`; without it `stubs/usertracks_null.cpp` stays). The scan of
  `User Tracks/` in the user folder, `sa-ufiles.dat`/`sa-utrax.dat`, the play modes, the last track, the 7-second
  minimum and the choice of decoder by extension are PC's; `.ogg`/`.wav` go to PC's Vorbis and WAV decoders.
- `port/linux/audio/usertracks_ffmpeg.cpp` implements what PC hands to Windows, behind PC's classes (the user's
  ruling: PC's code over a thin platform layer): `CAudioFileQT` (QuickTime: `.mp3`, `.aac`, `.m4a`, `.mov`) opens the
  path and gives 16-bit stereo at 44100 Hz, as PC's sound converter does; `CAudioFileWindowsMedia` (`CAEWMADecoder`,
  wmvcore: `.wma`, `.wmv`) reads the track's `CAEDataStream` through an AVIOContext, as wmvcore reads the IStream, and
  gives 16-bit stereo at the track's rate; `loadQuickTime`/`loadWmvcore` are true. Seeks drop the samples before the
  asked time, so `SetCursor` (the radio's start offset) lands where PC's would.
- The Win32 subset: `FindFirstFileA`/`FindNextFileA`/`FindClose` (sorted by name without case, as NTFS lists a
  folder), `GetFileAttributesA`, `TerminateThread` (pthread cancel; only `CancelScan` calls it, and nothing calls
  that), `CoUninitialize`.
- src/ (matching builds unchanged): `AEUserRadioTrackManager.cpp` leaves out shlguid/shlobj/wmsdk and the shortcut
  reader under `PLATFORM_LINUX` (a symlink stands for a `.lnk`), declares `CAudioFileWindowsMedia`'s port members;
  `AudioFileQT.h` gives `CAudioFileQT` the port decoder's pointer in place of QuickTime's members. One `GTA_PORT` fix:
  `readSaUtraxDat`/`GetTrackPath` tested CFileMgr's `FILE *` as an `s_native` for `<= 0`/`< 0`; on 32-bit Linux the
  stream thread's FILE comes from a malloc arena above 2 GB, so every user track failed to open (the main thread's,
  from the brk heap, passed). The ports test for NULL. Other `OpenFile(...) <= 0` tests in the game (AEPCBankLoader,
  fxLoad, text, jpeg) run on the main thread so far and were left.
- docs/linux-port.md: a [User tracks] section, the stub list, the inventory, items 47 and phase 3/6.

**Verified** (headless build with OpenAL and FFmpeg, i386, clang 21; the game in `bwrap` with its own `/dev`, no udev,
private `/tmp`, `--unshare-net`; OpenAL Soft's wave writer into the scratchpad, 16-bit; a debug switch, not committed,
that scans as the menu's "Scan user tracks" does and opens the Audio Setup screen on the MP3 player, which starts it as
PC's menu does):

- Test tracks made with FFmpeg's lavfi sines, 9 s each: `a_440.mp3`, `b_660.ogg`, `c_880.wav` (16-bit stereo,
  bit-exact header), `d_1100.flac`, `Sub/e_330.wma` (mono), `Sub/f_550.m4a` (AAC), and `g_short.mp3` (3 s).
- The scan wrote both files: 6 tracks (FLAC left out, as PC's table has no `.flac`), numbered by name with `Sub/`'s
  after the folder's own files, types QuickTime/Ogg/WAV/QuickTime/WMA/QuickTime.
- Sequential mode (rescanned with `g_short.mp3` moved out: 5 tracks), 82 s rendered and analysed per second (Goertzel on the test frequencies): 660 → 880 → 330 → 550 →
  440 → 660 → 880 → 330 → 550 → 440, 9 s each with no gap, 97 % of each second's energy in the one tone: tracks 1, 2,
  3, 4, 0 in order, through all four decoders (PC's Vorbis and WAV, the port's WMA and QuickTime).
- Random mode: 880, 330, 660, 880, 660, 880, 550, 440, 550, 880: never the same track twice running, as PC's
  `GetNextTrackID` does.
- With it in, the 3-second MP3 is refused (Initialise false under 7 s) and the player goes on to the next track, as
  on PC.
- Builds: the SDL2/GL ES 2 build, the headless build, `-DGTASA_PORT_USERTRACKS=null` (the stub), and the x86-64
  compile of the new and changed units.

**Seen, not fixed (PC's code paths; they happen with PC's own WAV and Vorbis decoders too):**

- A track at another sample rate than the last (a 22050 Hz Ogg after 44100 Hz ones) goes silent and the player stays
  on it: `CAEStreamingChannel::Service`'s switch calls `Stop(false)`, whose smooth fade stops the buffer again after
  the switch's `Play`. Cancelling the fade there made it play in a test (not committed): a `GTA_FIXES` candidate.
- Starting the MP3 player from the Audio Setup screen sometimes stalls with its first track prepared (stream status
  READY) and the radio in `RADIO_PLAYING`: the radio starts the stream from the last frame's status in
  `RADIO_WAITING_TO_PLAY`, before the stream thread has taken the new track. Seen in about half the runs of the forced
  start; not yet checked from a vehicle.

**Left:** the two above (#4696, #4697); the user tracks in a vehicle in a real playthrough; WMA's DRM-protected
files (FFmpeg can't read them, nor can anything on Linux).
