# 2026-11-18: FAKEMATCH #2740, UpdateVirtualChannels' second flag block is now a dead store

**Done**: `CAEBankLoader::UpdateVirtualChannels` (4e0450) still matches, with the second dead flag block (`bool bDebugLoop
= false; if (bDebugLoop) pSoundLengths[0] = LoopStartOffset;`) replaced by one statement after the if/else,
`pLoopTimes[VirtualChannel] = LoopStartOffset;`, which the next two stores overwrite with no call between. The top block
(48 + 1 statements, for the address sum's wrap) stays, so the tag stays. The previous attempt's partial change (the flag
dropped, the -1 arm as `= LoopStartOffset`) was 72 bytes off and is not kept.

**Learned**: a store cl drops as dead (overwritten before any call or read) still reads the variable until dead-store
elimination, so it keeps a def coloured as the variable's own (`add edi, edi; push edi`) the way a folded flag block does,
with no flag. The same store inside the else arm, right after the call, isn't dropped the same way (77 bytes off).
Unchanged (72-106 bytes off): a ternary, `!=` first, `-1 ==`, a UInt32 local, the call's result stored back in
LoopStartOffset, LoopStartTime declared -1, pLoopTimes written -1 (or the offset) first and then overwritten in an
`if (!= -1)`.

**Next**: the top block. A natural form would add the ~338 late temporaries ahead of the loop without code; an overwritten
store or an inlined helper that folds away is the kind of thing to measure.
