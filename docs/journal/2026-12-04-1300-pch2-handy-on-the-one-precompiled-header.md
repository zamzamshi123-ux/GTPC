# 2026-12-04: handy on the one precompiled header (#4885, pch2)

**Done:** handy.cpp compiles with precompiled.h, and precompiled_handy.h (precompiled.h's headers up to TxdStore.h, then
handy.h), its creator and its project entries go. 15 extra headers are left (14 after this one).

Three forms in handy.cpp stand in for the extra header, all tagged FAKEMATCH #4955 under the user's 2026-12-04 ruling
("anything tagged"):

| form | what it places |
|-|-|
| handy.h and 2DEffect.h read after RpClumpGetBoundingSphere (handy.h's own RenderWare includes and dma.h on the first lines) | GETANIMHIERARCHYFROMATOMIC's copy between cbsCalcMeanBSphereCenterCB and GetSkinHierarchy (734a10). Read first, a header's inline bodies are the unit's first IL and the copy comes ahead of every function |
| RpGeometryGetNum2dEffects written out in Get2DEffectAtomicCallback, with `extern RwInt32 g2dEffectPluginOffset;` | the callback, which now comes ahead of 2DEffect.h, stays in place (734850). A forward-declared inline whose body comes after its caller holds the caller to the end of the unit |
| autopilot.h read ahead of cbsCalcMeanBSphereCenterCB, only for its IL | cbsCalcMeanBSphereCenterCB in place (734970), cbsCalcMeanBSphereRadiusCB and RpClumpGetBoundingSphere still held (734ed0, 734fc0) |

**Learned:**
- A function between two include lines is held or not by the IL ahead of it, against the `.pch` offsets of what it
  inlines (docs/symptoms/2026-11-25-1428-*). Here the three cbs functions need a window: cbsCalcMeanBSphereCenterCB's
  key above `CVector::operator+=` (`.pch` 0x43c6) and cbsCalcMeanBSphereRadiusCB's (the centre's 0x264 bytes later)
  below `MagnitudeSqr` (0x47ed), so 0x43c6-0x4589. Of 41 headers measured at that line, only autopilot.h (0x4437) and
  AEScriptAudioEntity.h (0x4479) land in it.
- order.py (scratch) now checks static functions too, from the map's statics: the first try placed the copy but held
  cbsCalcMeanBSphereCenterCB, which the externals-only check missed and the full build caught (2-byte call
  displacements in ModelInfo and script).

**Gates** (on origin/main 0c2e7ac5d): in the PR.
