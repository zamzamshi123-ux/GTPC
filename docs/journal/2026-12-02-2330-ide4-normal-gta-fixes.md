# 2026-12-02: the IDE projects' Normal defines GTA_FIXES (ide4, #4835)

Built on #4846 (ide3's OpenAL Soft and FFmpeg for Normal, open and queued when this started), so this branch is
ide3's plus one commit.

The user's decision of 2026-12-02: Normal defines `GTA_FIXES` on both platforms, in every IDE generation `gen-ide.py`
writes, as the Linux and macOS ports do by default. (A second part, FFmpeg built from source for Win32, was dropped
by the user before anything was downloaded: Win32 keeps the real QuickTime.)

**What changed:** `GTA_FIXES` joins `NORMAL_DEFINES` in `tools/gen-ide.py`, so vs2005's, vs2010's and vs2025's
Normal (Win32 and x64, every project) define it; regenerated `ide/`. `ide/README.md` and `docs/decompiling.md` say so.
VS.NET 2002 has only Matching, which never defines it.

**What's under GTA_FIXES** (`src/`, 8 files): the stream channel's track switch (#4696), the radio's queue after a
play mode change (#4697), the bank loader's CD channel race (#4677), the wave decoder's seek to a whole frame
(#4702), the loading screen's last splash (#4676), the user track scan's working folder (#4758), the rain's frame rate
(#4799), and a line of sight to NaN (#4843, its report only under `PLATFORM_LINUX`). All are plain C++ with what
Normal already has (`CAESmoothFadeThread::CancelFade`, `CdStream.h`'s status, `CFileMgr::SetDir`).

**Compilers:**
- Visual Studio 2026 (MSVC 14.52) on the user's laptop: vs2025 Normal Win32 and x64, 0 errors; the cl lines carry
  `/D GTA_FIXES`; the only link warning is the LNK4217 for `EAXDirectSoundCreate8` that #4846 already had.
- VC10 (`deps/vc10`'s cl 16 under wine, ide1's script with `NORMAL_DEFINES`): all 554 of Normal Win32's files compile.
- VC8 (VS2005): not available here or in `deps/`, so not tried.

**On the laptop** (from the build folders with the game folder as the working folder, each run in its own
`GTASA_SCENE_USERDIR`, 90 s caps; ide3's scene hook and test switches plus a scratch one that holds the scene's car
still, none committed). OpenAL Soft's wave writer recorded each run; the tone per second tells the track:
- In CJ's house (area 3), on both platforms and both GPUs: `EAX environment 4` at -1200 mB, as before.
- x64, a 44.1 kHz `.m4a` (440 Hz) and a 48 kHz ADTS `.aac` (660 Hz) through FFmpeg: the two in turn for the whole run
  on the GTX 1050 and on the HD 630 (660, 440, 660, 440, 660, 440, about 12 s each). Without `GTA_FIXES` (#4846) the
  HD 630 went silent after the first.
- Win32 (QuickTime isn't on the laptop): a 48 kHz `.wma` (660 Hz) and a 44.1 kHz `.ogg` (440 Hz) in turn on both GPUs,
  and the `.wma` with a 44.1 kHz `.wma` on the HD 630. #4846's Win32 exe (no `GTA_FIXES`) with the `.wma` and the
  `.ogg` on the HD 630: the first track, then silence for the rest of the run, the stall.
- The first runs without the scratch switch were muddied: the car rolled off down the street and crashed (loud noise,
  then the radio off), which looked like a stall on the GTX 1050. Holding the car still removed it.
- Win32's `.mp3`, which goes to Windows Media without QuickTime, didn't play in either build (the player skipped it
  or stayed silent on it). Not looked into here.

**Gates** (Linux, the final tree): build.py `matches`; `gta_sa.exe` and `gta_sa_original.exe` 23343eaae1b8ec10…;
`gta_sa_normal.exe` = `config/gta_sa_normal.sha256`; try-func `0 failed`; `--nonmatching --link-only` built;
check-relocation 0 bytes differ with no pointer to explain them; `link7.py --nonmatching --check` 0; `gen-ide.py
--check` 0; check-build-tools 0 problems.
