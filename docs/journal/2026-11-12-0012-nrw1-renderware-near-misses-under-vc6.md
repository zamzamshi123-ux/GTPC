# 2026-11-12: RenderWare near-miss drafts under VC6 (nrw1)

**Done**
- Took the RenderWare drafts scoring at least 0.95 under VC6 that rw14 hadn't claimed (rw14's #1839 took the 1.0000
  ones). 13 matched with `/DNONMATCHING` as they were and match out of their `#ifdef`: `RwTextureStreamRead`,
  `RwTextureStreamWrite`, `_rpSkinSplitDataStreamRead/Write`, `_rpMaterialListStreamRead/Write`, `RpWorldPluginAttach`,
  `_rpUVAnimCustomDataStreamRead`, `RpMaterialStreamRead/Write`, `RxPipelineClone`, `RpLightGetConeAngle`,
  `_rwPluginRegistryWriteDataChunks` (and `WorldClose` is `static` again, as RpWorldPluginAttach takes its address).
- Seven more with small source changes: `RwResourcesSetArenaSize` (early return), `_rpTriStripGetStrip` (index-first
  tests in the inlined helpers, which are now compiled), `RtQuatTransformVectors` (`(quat->real * quat->real) - ...`),
  `_TraceClusterScopes` (Android's `_ScopeTraceMerge` with initialised declarations), `RpWorldCreate` (memset for
  texCoords), `TriStripJoin` (a free in each branch, as Android), and the comments of the ones left now say what VC6 does.

**Learned**
- docs/symptoms/2026-11-12-0012-vc6-an-inlined-helpers-locals-want-their-initialisers-at-the-declaration.md
- docs/symptoms/2026-11-12-0012-vc6-old-9044-epilogue-notes-were-early-returns-and-per-branch-calls.md
- Brackets round a product before a subtraction moved an integer test's scheduling under VC6, as under cl 13
  (`RtQuatTransformVectors`).
- `RwEngineOpen` (7f2f70) matched with `EngineOpen` a plain `static` and `memcpy(RwEngineInstance, ...)`, but rw16 had
  claimed it first; noted on #363 rather than committed.

**Left**
- `_rwTextureOpen` (7f3ea0, 1 byte), `assignindex` (80b5d0, 2): the `RwEngineInstance` + offset `lea` register order.
- `DecodeAlpha3BitLinear` (81f0c0, 2): one reload register; as a `static` VC6 inlines it into `_rwD3D9DecompressDXT5`.
- `_rpMatFXD3D9AtomicMatFXDefaultRender` (812ac0, 2): a copy scheduled one instruction late.
- `_rxD3D9VertexShaderWorldSectorAllInOneNode` (75ea00, 5): two stack slots.
- `RpGeometryTransform` (74bfe0, 5): bageomet.c is still on cl 13 (config/renderware-cl13.txt).
- `TriStripFollow` (75a370, 12; not claimed): two stack slots swapped, declaration placement didn't move them.
