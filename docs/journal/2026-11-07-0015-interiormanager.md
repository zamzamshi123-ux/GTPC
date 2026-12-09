# 2026-11-07: InteriorManager_c's small functions from source

**Done**: 18 of #194's 24 functions, from Android's source, with the if chain in AreAnimsLoaded and the if/else in SetEntryExitPtr, whose `?:` keeps pLink in esi. CInteriorAttr moved to 2DEffect.h, where C2dEffect now declares it, and C2dEffect stays 0x40 bytes.

**Learned**: AreAnimsLoaded's `blockIndex` is uninitialised for an unknown group, in the original too: that path loads the argument's slot, and the compiler duplicated the tail into each branch.

**Next**: Update, GetVisibleEffects, IsInteriorEffectVisible and PruneVisibleEffects are in asm, not tried. So are the constructor and destructor, which need InteriorGroup_c's (`Interior_stuff_ctor` and `Interior_stuff_dtor`), filed under InteriorLounge.cpp.
