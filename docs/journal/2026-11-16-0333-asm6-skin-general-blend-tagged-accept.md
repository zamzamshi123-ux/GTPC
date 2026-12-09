# 2026-11-16: _rpD3D9SkinGenericMatrixBlend accepted with FAKEMATCH tags (asm6)

**Done.** 7c9da0 `_rpD3D9SkinGenericMatrixBlend` matches rpskin.lib's object (= the exe). Two natural changes, both
backed by Android's x86matbl.cpp and the object's own tests, gave the SDK's integer code: the weighted arm tests
originalNormals, and the weights are read through `&matrixWeightsMap[i]` (578 -> 224 bytes). A search of each sum's
bracketings, operand orders and term orders got it to 10 bytes. Volatile reads of the first-loaded operand in the
normal x and z sums made it exact. One text per sum, the same at all five uses, is exact, so the sums are file macros
again (FAKEMATCH #2762).

**Left:** 7ca410 `_rpD3D9SkinGenericMatrixBlend2Weights`, now 174 bytes off (from 439) with the same originalNormals
tests. Its arm-1 point y line schedules `add esi, 12` one node early (note in the draft).

**Learned:** a bracket round a whole sum, or round a volatile read, is a paren node to VC6. A macro's sum then has to be
unbracketed where it's assigned and bracketed only where it's scaled.
