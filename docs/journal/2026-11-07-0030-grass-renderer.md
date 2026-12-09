# 2026-11-07: CGrassRenderer from source, but for DrawTriPlants

**Done:** #227. 15 functions of `PC_GrassRenderer.cpp` match, from Android's source. `DrawTriPlants` is a draft.

**Learned:** `GenPointInTriangle` is a real call here, at 5dab00, though Android's is inline in the header and `functions.csv`
gives that address to `CustomCarEnvMapPipeline.cpp`. `SetCurrentScanCode` stores to a global, where Android's is empty, and
its name is unknown. `GetPPTriPlantPtr` has no `m_currentIndex > 0` test. `Flush` needs its NULL in a `default`, with no
initial value, for the jump table's order.

**Decided:** `DrawTriPlants` stays a draft: its code lines up, but the original keeps the index on the stack and walks V1, V2
and V3 with a pointer each. With it out of the matching build, `setMatColourAndTextureCB` and `SetMaterialColourAndTexture`
aren't emitted, so they stay in asm, with their labels renamed to Android's where the draft needs them. So does
`CPPTriPlantBuffer`'s constructor, sub_5DB090, and the empty destructor, nullsub_359, as a defined global with a constructor stops the link
([symptom](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)). sub_5DAC60, sub_5DB260, sub_5DB270, sub_5DB2D0, sub_5DB2E0,
sub_5DB2F0 and nullsub_360 stay, as nothing refers to them and nothing shows their class. `dummy_5DB290`, `nullsub_133`,
`dummy_5DB2B0` and `nullsub_132` stay too: they're a constructor and destructor pair each, only used by the dynamic initialisers
at 850940, 850970, 856720 and 856740, whose objects aren't known.

**Next:** the walking pointers in `DrawTriPlants`. It's the same family as `CSkidmarks::Render`.
