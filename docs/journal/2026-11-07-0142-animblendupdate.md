# 2026-11-07: AnimBlendUpdate.cpp (#103)

**Done:** the 19 functions of the file itself match: `CDefaultAnimCallback::DefaultAnimCB`, `CAnimBlendAssociation`'s
`UpdateTimeStep`, `UpdateTime` and `UpdateBlend`, `RpAnimBlendNodeUpdateKeyframes`, `RpAnimBlendClumpGetFirstAssociation`,
`CQuaternion::Normalise`, the eleven frame callbacks and `RpAnimBlendClumpUpdateAnimations`. Android's source gave nearly all
of it, and 11 functions matched at the first try.

**Learned:** this build differs from Android in places. `UpdateBlend` tests `m_fBlendDelta` before clearing it, and
`RpAnimBlendClumpUpdateAnimations` passes the blend ratio to `UpdateTime`. Three symptoms cover the loops, the bitfield
accessors and the arguments in `eax`.

**Decided:** the label `crashRelatedToPlayerSkin` was renamed to `FrameUpdateCallBackSkinned`'s, as it failed the name check,
and Android calls that function this. `DefaultAnimCB` went inline in `TaskAnims.h`, as Android has it. The 20 functions from
`sub_4D3780` to `sub_4D38E0` stay in asm: nothing refers to them, nothing here uses them, and most can't be tied to a class.
`sub_4D38E0` is a vector deleting destructor calling `CAnimBlendAssocGroup`'s destructor, so it's for whichever file does the
`delete[]`.

**Next:** those 20, once the chunks around them say what they are. Three FAKEMATCH issues, #662 to #664.
