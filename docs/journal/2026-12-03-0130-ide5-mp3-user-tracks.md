# 2026-12-03: .mp3 user tracks without QuickTime, typed QuickTime's by the auto scan (ide5, #4857)

ide4 found that the IDE projects' Normal | Win32 (vs2025; QuickTime kept on Win32) on the user's laptop never played
an `.mp3` user track, with or without `GTA_FIXES`, where `.wma` and `.ogg` played. QuickTime isn't installed there.

**What PC does with an `.mp3`:** QuickTime's (`CAudioFileQT`) when QuickTime is installed, otherwise Windows Media's
(`CAEWMADecoder`, wmvcore's synchronous reader). The switch is in `CUserTracksStuff::InitializeUtrax` (4f35b0): when
`loadQuickTime` fails it writes `USER_TRACK_WMA` over `audioFileTypes[1]`'s type (8cbb3c, the `.mp3` row). The scan
reads that table when it types each file into `sa-utrax.dat`.

**Cause: PC's own order.** `CAEAudioHardware::Initialise`, with *Automatic Media Scan* on, runs the scan
(`startUtraxThread`, waiting for it) before its `InitializeUtrax`. So that scan still sees `.mp3` as QuickTime's and
writes type 4. Then `InitializeUtrax` finds no QuickTime, and `CreateDecoder` refuses every such track
(`m_bDecoderAvailable[USER_TRACK_QUICKTIME]` is false). A scan from the menu comes after `InitializeUtrax`, so it
types the `.mp3` as Windows Media's (3) and the track plays. Automatic Media Scan is off by default. ide3's test switch
(`GTASA_TEST_SCAN`) turns it on, so every scratch run took the broken path. The original exe has the same code
(byte-matching; 4f35b0 disassembled: `mov dword ptr [0x8cbb3c], 3` only when `loadQuickTime` (4e7c70) returned 0).

Nothing on Windows 11's side is missing. A scratch program (not committed) on the laptop opened ide4's 12 s stereo
`c_440.mp3` (FFmpeg-made, ID3v2.4) with wmvcore's `WMCreateSyncReader` three ways: `Open` by name, `OpenStream` on a
copy of `CAEDataStream`'s IStream (its quirks kept), and `OpenStream` on `SHCreateStreamOnFileEx`. All three gave one
audio stream, PCM 2 channels 16-bit 44100 Hz, `Duration` 12071 ms, and 462 samples (2,126,784 bytes) to the end. The
`sa-utrax.dat` files of ide4's Win32 MP3 runs all have `c_440.mp3` as type 4.

**Fix (`GTA_FIXES`):** `CreateDecoder` checks for a track typed QuickTime's when QuickTime isn't available. It takes
that track's type again from its path's extension with `getAudioFileTypeByName`, so from the table as `InitializeUtrax`
left it. An `.mp3` becomes Windows Media's. An `.aac`, `.m4a` or `.mov` stays QuickTime's and is refused, as before.
This also mends a `sa-utrax.dat` written before the fix. Without `GTA_FIXES` (the matching builds) nothing changes.

**On the laptop** (vs2025 Normal, VS 2026 / MSVC 14.52, from ide4's tree with only this file changed and ide3's/ide4's
scratch switches, none committed; run from the build folders with the game folder as the working folder, each run in
its own `GTASA_SCENE_USERDIR`, 90 s caps, GTX 1050; OpenAL Soft's wave writer, then the left channel's 440/660 Hz
power each second):

| Build, tracks | Tones after the retune to the MP3 player |
|---|---|
| Win32, ide4's exe (no fix), `c_440.mp3`, auto scan | none: silence for the whole run |
| Win32 with the fix, `c_440.mp3`, auto scan | 440 for the rest of the run |
| Win32 with the fix, `c_440.mp3` + `d_660.wma`, auto scan | 660, 440, 660, 440 (11-12 s each) |
| Win32, ide4's exe (no fix), no auto scan, `sa-utrax.dat` typed 3 as a menu scan writes it | 440 for the rest of the run |
| x64, `c_440.mp3` + `d_660.wma` | 660, 440, then silence (twice): #4858 |
| x64, `c_440.mp3` alone | 440 for the whole run (FFmpeg `mp3float`) |
| x64, `d_660.wma` + `f_440.wma`; `a_440.m4a` + `d_660.wma` | the two in turn for the whole run |

Both platforms built with 0 errors (only the LNK4217 for `EAXDirectSoundCreate8` that #4846 already had).

**x64:** FFmpeg plays `.mp3` there (`loadQuickTime` is true, so the scan types it QuickTime's and `CAudioFileQT`'s
FFmpeg port decodes it). Win32 doesn't need another MP3 decoder: wmvcore decodes MP3 on Windows 11, as it did on PC,
and QuickTime stays Win32's for `.aac`/`.m4a`/`.mov`, as the user chose. New, not fixed here: on x64, after FFmpeg's
`.mp3` ends, a wmvcore `.wma` doesn't follow and the player goes silent. FFmpeg's `.m4a` followed by the `.wma`
doesn't stall. Opened as #4858.

**The original exe** wasn't run with this track. Its user folder is the real My Documents, outside `C:\gtasa-test`.
Its code is the same as the matching build's, so it has the same order: no `.mp3` without QuickTime when Automatic
Media Scan is on, and the `.mp3` plays through Windows Media after a menu scan.

**Gates** (Linux, the final tree): see the pull request.
