# 2026-12-02: the IDE projects' Normal on OpenAL Soft and FFmpeg in place of EAX and QuickTime (ide3, #4835)

Built on #4844 (ide2's Normal x64, itself on ide1's #4840; both open). The user's decision of 2026-12-02: the Linux
port's DirectSound on OpenAL with EFX's reverb for EAX (Win32 and x64), its FFmpeg decoder for QuickTime's user
tracks, both on prebuilt libraries (downloads approved), linked dynamically with their licences.

**Downloads** (each in its own `deps/` folder, by `tools/fetch-deps.py`, checked against its sha256):

| What | From | Size | sha256 |
|---|---|---|---|
| OpenAL Soft 1.25.2, `openal-soft-1.25.2-bin.zip` | openal-soft.org/openal-binaries (the GitHub release's asset is the same file: GitHub lists this sha256 for it; no signature is published) | 18,574,944 | `67a0c4b800bd860c93c04f38caf8cbe4875f9c84700ac430efc451f70e265434` |
| FFmpeg 8.1.4 LGPL shared win64, `ffmpeg-n8.1.4-win64-lgpl-shared-8.1.zip` | BtbN's FFmpeg-Builds (now github.com/FFmpeg-Builds/FFmpeg-Builds), release `autobuild-2026-12-02-15-56` (GitHub's listed sha256) | 81,589,117 | `0bb240b7edbdc115c647ae84164180412c0efa47fadffd2ba4ab70119f7d8bbd` |

`extract-deps.sh` keeps only what the build needs in `build/`: OpenAL Soft's `AL/` headers, both platforms'
`OpenAL32.lib` and `soft_oal.dll` (as `OpenAL32.dll`, the name its readme gives it), `COPYING` and `LICENSE-pffft`;
FFmpeg's avformat, avcodec, avutil and swresample headers, import libraries and DLLs (the four import nothing else of
FFmpeg's) and `LICENSE.txt` (LGPL-3.0: BtbN's LGPL builds enable version 3).

**No 32-bit FFmpeg**: BtbN builds win64 and winarm64 only, and the FFmpeg site's other Windows build (gyan.dev) is
64-bit too. The 32-bit builds found are third parties': sudo-nautilus/FFmpeg-Builds-Win32 (a fork of BtbN's, last
built 2023-05-29, FFmpeg 6.0), and a winget package "Defisym.FFmpeg.LGPL.Shared". Nothing was downloaded; Win32 keeps
QuickTime 6 (it has it), as the user said.

**What changed:**
- `port/linux/audio/dsound_openal.cpp` builds on Windows too (`_WIN32` only; the Linux text after preprocessing is
  the same, checked with `unifdef -U_WIN32`): compiled against the SDK's `dsound.h` as the game is, so each
  interface has all its methods (the ones PC never calls return `DSERR_UNSUPPORTED`); the pthread mutex, the monotonic
  clock and the reference counts' atomics on Win32's (SRW locks, the performance counter, interlocked adds); the GUIDs
  not defined again (the game defines dsound.h's and eax.h's under `initguid.h`).
- `port/linux/audio/usertracks_ffmpeg.cpp`: on Windows only the QuickTime half (Windows Media stays wmvcore's), the
  path from the ANSI code page to UTF-8 for FFmpeg. `src/Game/Audio/AudioFileQT.h`: `CAudioFileQT`'s port member also
  under `GTASA_PORT_USERTRACKS_FFMPEG` (no matching build sets it).
- `tools/gen-ide.py`, vs2025 only (VS2005's and VS2010's compilers can't read FFmpeg's C99 or OpenAL Soft's headers):
  `GTASA_PORT_AUDIO_OPENAL` on both platforms and `GTASA_PORT_USERTRACKS_FFMPEG` on x64 in place of
  `GTASA_PORT_NO_EAX`/`GTASA_PORT_NO_QUICKTIME`; `dsound_openal.cpp` in the game (no forced include, OpenAL's
  headers), `usertracks_ffmpeg.cpp` on x64 with `AudioFileQT.cpp` left out there; no `dsound.lib`, `eax.lib` or
  `dsound.dll` delay load; `OpenAL32.lib` (+ FFmpeg's four on x64); Copy file items for `OpenAL32.dll` (Win32's or
  Win64's), and on x64 FFmpeg's DLLs beside D3DX's. Regenerated `ide/vs2025`.
- `tools/fetch-deps.py`, `extract-deps.sh`, `package-deps.py`, `ide/README.md`, `docs/third-party.md`, README.md's
  deps table, `config/deps-zip.sha256` and the zip's size in README.md.

**On the laptop** (VS 2026 18.12.1, MSVC 14.52, vs2025 `msbuild /p:Configuration=Normal`, with main merged into the
copy for #4834, the scene hook and scratch switches, none committed: one that writes stderr to a file, one that scans
the user tracks as the menu's auto scan does, and one that puts the player in the scene's car and retunes it to the
MP3 player; each run in its own user folder, 90 s caps; the exes run from their build folders, where the DLLs are,
with the game folder as the working folder, so nothing in `game-clang` was replaced):

- Win32 and x64: 0 errors; the link warns LNK4217 for `EAXDirectSoundCreate8` (eax.h declares it dllimport).
- Both platforms on both GPUs (`nvidia-smi` lists `gta_sa.exe`; `gta_sa_ide3.exe` runs on the HD 630): "OpenAL 1.1
  ALSOFT 1.25.2 on OpenAL Soft on Altavoces (2- High Definition Audio Device), 48000 Hz, EAX on EFX"; in CJ's house
  (area 3) `EAX environment 4` (living room) at -1200 mB, as in the intro's interior, and room -10000 mB outdoors.
  Frame rates in the house: x64 125 fps GTX 1050 / 122 HD 630, Win32 120 / 121.
- x64 user tracks (a 440 Hz `.m4a` and a 660 Hz ADTS `.aac`, 12 s each, made with FFmpeg's lavfi here): the scan
  types both QuickTime's; FFmpeg opens them (`aac, 44100 Hz` and `aac, 48000 Hz ... out 44100 Hz`); OpenAL Soft's wave
  writer (`ALSOFT_DRIVERS=wave`) recorded, per second, the playing track's tone 3 dB under the whole: on the GTX 1050
  440, 660, 440, 660 for 12 s each; on the HD 630 the 440 track, then silence with the second opened, PC's own stall
  (#4696/#4697, fixed only under `GTA_FIXES`, which Normal doesn't define).
- Win32 user tracks: the same scan, but QuickTime for Windows isn't installed on the laptop, so the MP3 player had
  nothing it could decode and no tone was recorded, as on PC without QuickTime.

**Deps zip** (built, not uploaded): the public zip (sha256 `cfa30304...`, 2973 files, 82,188,325 bytes) plus 159 files
appended with Python's zipfile (`deps/dxsdk-d3dx/build` 4, `deps/openal-soft/build` 13, `deps/ffmpeg-win64/build`
142), the old entries unchanged and first: 3132 files, 136,589,353 bytes, sha256 `b0b47199...`.

**Gates** (Linux, the final tree): see the pull request.
