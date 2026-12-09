# 2026-11-06: CAnimBlendHierarchy

**Done:** 20 functions of `src/Game/Animation/AnimBlendHierarchy.cpp` from source: 17 from #100, with the sequence inlines this file
emits (4cf1f0, 4cf220, 4cf250) and the vector deleting destructor (4cf590), and 3 from #101.

**Learned:** `GetSequenceBlock` is more than Android's, as it goes through `GetCompressedKeyFrame(0)` or `GetKeyFrame(0)` by the
compressed flag, both with an unused read of the translation bit. The time loops write `x = x - y` in full and test `j >= 1`,
and `MoveMemory` sets `bMoved` with an `if`, not `|=`.

**Decided:** 4cf190, 4cf1d0 and 4cf1e0 are `CAnimBlendClumpData`'s, and wait for `AnimBlendClumpData.h`, which is in #107's pull
request.

**Next:** `AnimBlendClumpData.cpp` with #99's three (4cf0e0 to 4cf140), once that's merged.
