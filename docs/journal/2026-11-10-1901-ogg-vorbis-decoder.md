# The Ogg Vorbis decoder

## Done

- `src/Game/Audio/AEVorbisDecoder.cpp` is the PC's Ogg Vorbis decoder (#137), `CAEVorbisDecoder` (5023f0-502700),
  written from the asm, as Android has `CAEMP3Decoder` in its place. It reads a `CAEDataStream` through vorbisfile
  (`ov_open_callbacks`, `ov_read`, `ov_time_*`) with four callbacks on the stream, and with its second argument set it
  refuses a stream shorter than 7 seconds.
- 13 functions match: the constructor, the destructor and its scalar deleting one, `GetStreamID`, `FillBuffer`,
  `GetSampleRate`, `GetStreamLengthMs`, `GetStreamPlayTimeMs`, `SetCursor`, and the read, seek, close and tell
  callbacks.
- `Initialise` is a draft 10 bytes off.
- The vtable's label is `_ZTV16CAEVorbisDecoder` now, like the others, and `Initialise`, `FillBuffer` and `SetCursor`
  have second labels with their names in them, for the name check
  ([a label that disagrees with the real name](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)).

## Learned

- The constructor's stores came out in the original's order only with four members in the initialiser list and
  `m_pOggFile` and the callbacks in the body (the callbacks in the order read, close, seek, tell): the list's stores
  keep their order, and `bStream`'s load goes to the top with its store after the vtable's.
- The close callback has no return after `Close()`: the original's result is what `Close` leaves in `eax`, and with a
  `return` cl doesn't make the tail jump.
- `Initialise` keeps 0 in `ebx` (for the `NULL` and 0 arguments, the compare with `m_bCheckLength` and the stores) only
  with a `bResult` local that's set to `true` somewhere. With `return false` written out, cl puts 0 in no register.

## Left

- `Initialise`'s end: the original repeats it for a stream that's too short, with its own `xor al, al`, where cl
  jumps to the one that returns `bResult`.
