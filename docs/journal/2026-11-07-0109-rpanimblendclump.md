# 2026-11-07: RpAnimBlendClump

**Done:** 40 functions of `src/Game/Animation/RpAnimBlendClump.cpp` from source: 38 of #108, and 4d6240 and 4d6270 from #107, the
two callbacks of `RpAnimBlendClumpFindFrame`.

**Learned:** `RpAnimBlendClumpInitSkinned` has `RwV3d BonePositions[64] = {0}` declared at its first use, where Android has a
`memset`: the original stores the first word and `rep stosd` does the other 191. `_N`'s counters are `if (Counter == N)`, then
`Counter++`. `GetMainPartialAssociation` is a plain `if (A && B)`.

**Decided:** 4d6c70, 4d6c90 and 4d6ca0 stay in asm. 4d6ca0 is called from `CAudioEngine::Reset`, and the three look like an audio
class's, whatever `functions.csv` says. `handy.h` here has only what this file uses.

**Next:** `AnimBlendUpdate.cpp` (#103).
