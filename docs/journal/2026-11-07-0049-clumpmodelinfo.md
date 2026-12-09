# 2026-11-07: CClumpModelInfo from source

**Done**: 19 of #91's 26 functions match, from Android's `ClumpModelInfo.cpp`: Init, Shutdown, DeleteRwObject, the two
static atomic callbacks, SetClump, both CreateInstance, SetAnimFile, ConvertAnimFileIndex, SetAtomicRendererCB, the four
frame callbacks, GetFrameFromId, GetFrameFromName, FillFrameArray and SetFrameIds. The constructor, the destructors and the
four inline virtuals (`4c56f0`-`4c5750`, `4c62b0`) are left: they sit among the other model infos' inlines that
`ModelInfo.cpp`'s stores use, and nothing in this file constructs a `CClumpModelInfo`, so it doesn't emit them.

The static callbacks' labels, `setAtomicHAnimHierarchyCB` and `atomicSetupLightingCB`, weren't Android's names, so they
became `_ZL25SetHierarchyForSkinAtomicP8RpAtomicPv` and `_ZL15SetAtomicPipeCBP8RpAtomicPv` (SetClump and CreateInstance
call them where Android's do). `CColModel` now derives from a `CBoundingBox` holding the box and sphere, for
`GetBoundingBox`'s return.

**Learned**: Android's two-read `RpGeometryGetNum2dEffects` gives the original's registers where the `pData` form didn't,
which also turns #89's SetAtomic draft into a match. Parentheses decide a float sum's order (FAKEMATCH #628). The eight
placeholders before `Init` are this file's inlines and `CheckBones`, still under #90.

**Next**: SetAtomic (#89) can be accepted as it is. The eight placeholders at `4c4da0`-`4c4e30` can be compared from this
file once #90 lets them go. The constructor and inline virtuals come with `ModelInfo.cpp`.
