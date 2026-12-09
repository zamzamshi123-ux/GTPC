# 2026-11-06: CAnimBlendSequence

**Done:** 17 functions of `src/Game/Animation/AnimBlendSequence.cpp` from source: the 11 of #102 that have a caller, and six
that `config/functions.csv` gives to `AnimBlendHierarchy.cpp` (#101) though they're this class's or its inlines: 4d0b70 to
4d0bc0 and the constructor.

**Learned:** `RemoveQuaternionFlips` needs the temporaries of `DotProduct(CQuaternion, CQuaternion)`, and `SetNumFrames` two calls
where Android has one. See `docs/symptoms/`.

**Decided:** 4d12b0 to 4d1380 stay in asm. Nothing calls those eight, so nothing in this file would emit them, and three of them
only look like `CQuaternion`'s `GetLengthSquared`, `operator+=` and `operator-=`.

**Next:** those eight, once a file that uses them turns up.
