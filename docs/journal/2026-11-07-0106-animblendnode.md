# 2026-11-07: CAnimBlendNode

**Done:** 26 functions of `src/Game/Animation/AnimBlendNode.cpp` from source, the rest of #101: 15 of the class's, and 11 inlines
that this file emits, of `CQuaternion`, the compress functions, `GetTimeStep` and `InitSlerp`. The labels `packAnimationFrameRotation` and
`unpackAnimationFrameRotation` were renamed to Android's `CompressQuaternion` and `DecompressQuaternion`, for the name check.

**Learned:** `fAlpha` is a ternary in all four places. `GetEndTranslation` and `GetEndTranslationCompressed` go through
`GetKeyFrame` where Android's source has a cast, and the first does so ahead of the translation test. The other differences from
Android were the order of assignments, and `numKeys <= 1` for `numKeys < 2`.

**Next:** `AnimBlendUpdate.cpp` (#103) is what calls these.
