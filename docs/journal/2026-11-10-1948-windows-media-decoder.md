# The Windows Media decoder

## Done

- `src/Game/Audio/AEWMADecoder.cpp` is the PC's Windows Media decoder (#137), `CAEWMADecoder` (502720-502ee0), written
  from the asm, as Android doesn't have it. It reads a user track through the Windows Media Format SDK's synchronous
  reader: `WMCreateSyncReader` from wmvcore.dll, which `loadWmvcore` loads at runtime, `OpenStream` on the
  `CAEDataStream` (an `IStream` on the PC), the audio stream's number from the profile, a 16-bit stereo output, and the
  length from the header's "Duration". A stream shorter than 7 seconds doesn't initialise.
- 14 functions match: the constructor, the destructor and its scalar deleting one, `Initialise`, `GetStreamID`,
  `GetSampleRate`, `GetStreamLengthMs`, `GetStreamPlayTimeMs`, `SetCursor`, the audio stream's lookup (502990, the
  SDK samples' `GetStreamNumbers`), `loadWmvcore`, `unloadWmvcore`, a `WMCreateSyncReader` through the DLL (502c10),
  and an empty `__stdcall` function with two arguments (502ee0). Nothing calls the last two.
- `FillBuffer` is a draft.
- The SDK's headers aren't in deps, so the file declares the interfaces it uses itself, each with every slot up to the
  last one it calls, in the SDK's order.
- The vtable's label is `_ZTV13CAEWMADecoder`, and the seven slots with `CAudioFileWindowsMedia__` labels have
  second labels with their names in them, for the name check
  ([a label that disagrees with the real name](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)).

## Learned

- `MemoryMgr.h` has to come before `windows.h`, whose `MoveMemory` is a macro.
- The stream type check is `WMMEDIATYPE_Audio == streamType`, the SDK samples' order: the other way round, `repe
  cmpsd` gets its operands in the other registers.
- `Initialise` is one nest of `if (SUCCEEDED(...))`, with the release after `OpenStream` fails as the `else`: as an
  early `if (FAILED(...))` it comes before the rest instead of at the end.
- `loadWmvcore` returns `true` from inside the check that `WMCreateSyncReader` works, and clears the pointer after it.
- The buffered bytes' checks are unsigned `> 0` (`jbe`), and the second one is repeated (`else if`), as in the
  original.

## Left

- `FillBuffer`: the original tests its loop at the top, with the total on the stack, the size in `ebp`, and a `jmp`
  back. cl puts the test at the bottom, with the total in `ebp`. A `while (true)` with a `break`, an `if` in place of the
  `continue`, and `size - total` written out each time didn't move it.
