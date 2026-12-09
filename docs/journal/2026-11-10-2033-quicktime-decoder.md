# The QuickTime decoder

## Done

- `src/Game/Audio/AudioFileQT.cpp` is the PC's QuickTime decoder (#127), `CAudioFileQT` (4e7770-4e7cb0), written from
  the asm, as Android doesn't have it. It opens a user track as a movie through QuickTime for Windows. It reads the
  first sound track's description and decompression atom, and decodes to 44.1 kHz 16-bit stereo through a sound
  converter. The converter's callback reads the track's samples with `GetMediaSample`, like the SoundConverter
  examples in QuickTime's SDK.
- 15 functions match:
  - the constructor, the destructor and its scalar deleting one;
  - `Initialise`, `FillBuffer`, `GetStreamID` (the track's number), `GetSampleRate`, `GetStreamLengthMs`,
    `GetStreamPlayTimeMs` and `SetCursor`;
  - the sound description's reader (4e7a80) and the converter's callback (4e7b80);
  - `loadQuickTime`, `unloadQuickTime`, and the unused copy of `loadQuickTime`'s start (4e7960,
    `quickTimeShit3_notUsed`).
- The movie's opening (4e7990) is a draft, one instruction off.
- The QTML functions the asm calls are stubs in the exe (`mov eax, selector` / `jmp` to the dispatcher). The SDK's
  `qtmlClient.lib`, in `deps/qt6sdk`, names each selector, so the alias rows go from the SDK's names to the `sub_`
  labels: `quickTimeShit1` and `quickTimeShit2` are `InitializeQTML` and `EnterMovies`, and 819770 is
  `TerminateQTML`. The SDK's headers aren't on the include path, so the file declares what it uses.
- The movie's opening has a second label with its name in it, for the name check: a draft isn't recorded for it. The
  label also has its row in `config/labels/`, which the draft's accept had written before the label existed, for
  the nonmatching link.

## Learned

- `GetSampleRate` only matches as `if (m_bInitialised == false) return -1; else return m_nSampleRate;`. As
  `if (m_bInitialised) ...` or a `?:`, cl branches past `or eax, -1`. With a `rate` local set to -1, it loads the bool
  into `dl`.
- The callback adds `durationPerSample * numberOfSamples` to the time before it stores the product as the sample
  count, with the product written out twice.
- `Initialise`'s sound info is 0x44 bytes: its frame is 0x48, with the atom's pointer.
- The movie's opening sets `resID` to 0 just before `OpenMovieFile`, not where it's declared.

## Left

- The movie's opening (4e7990): the original returns `invalidTrack` with `mov eax, 0FFFFF827h`, cl with `mov ax`.
  Neither a literal, a cast, an `#define`, nor `err = invalidTrack; return err;` changed it.
