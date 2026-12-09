# VC6 drops a static helper whose only out-of-line caller is a draft

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: calls

**Symptom:** `try-func.py` says a matched static helper "isn't in" a RenderWare file built with VC6 ("cl drops a static
function nothing here calls"), where cl 13 kept it. The SDK's object for the file keeps the helper because some large
function calls it out of line; VC6 emits a static's body after that first caller, not where it's defined. When that
caller is a draft, only the matching callers are compiled, and VC6 inlines the helper into all of them. Seen with
`GeometryAnnihilate` (74d6d0, called from the `RpGeometryStreamRead` draft), `DestroyClumpLight` and
`DestroyClumpCamera` (from the `RpClumpClone` and `RpClumpStreamRead` drafts), `CountLight` (from `RpClumpStreamWrite`),
and the three `d3d9device.c` helpers (from `D3D9System`).

**Try:** look up who calls the helper in the SDK's object (`objdump -dr` on the member of `rwcore.lib` or `rpworld.lib`;
a static helper's section comes right after its first out-of-line caller's). If it's already external with a FAKEMATCH,
keep that and drop only the `__forceinline` cl 13 needed: `GeometryAnnihilate` and `RpGeometryDestroy` as plain
functions matched in `bageomet.c`. A `static` one can only come back once its caller matches, or with that caller's draft
compiled in the matching build if VC6 then keeps the call (the `RpClumpStreamRead` draft does for `DestroyClumpLight`
and `DestroyClumpCamera`, and baclump.c compiles it for them now). `CountLight` came back with no extra compiled draft:
once `RpClumpForAll*` had their real bodies, `RpClumpStreamWrite` matched and keeps the call itself
([2026-11-12-0030](../decompiling.md#conditions-switches-and-branch-layout-flow)).

**More (2026-11-12, FAKEMATCH cleanup b):** compiling the callers' drafts in the matching build brought back as statics
`ReallocAndFixupSuperBlock`, `PipelineTopSort` and `_NodeCreate` (p2define.c), `MatrixInvertGeneric` and
`MatrixOrthoNormalize` (bamatrix.c), `BMPImageSetSpan` (rtbmp.c), `D3D9SelectConvertFn` and
`D3D9Image32GetFromD3D9Raster` (d3d9convrt.c), `ImageGetScratchMem` and `ImagePathForAllFullNames` (baimage.c),
`TextureDefaultMipmapRead` (batextur.c) and eleven bameshop.c helpers. Whether VC6 keeps a static out of line can depend
on how many callers it sees: `ReallocAndFixupSuperBlock` is inlined into the matched `RxPipelineLock` until the
`RxLockedPipeUnlock` draft is compiled too, `_NodeCreate` into `RxLockedPipeReplaceNode` until `RxLockedPipeAddFragment`
is, and `MatrixInvertGeneric` breaks `RwMatrixQueryRotate` until `RwMatrixInvert` is. A compiled static draft that a
matched function calls needs a `__local_<unit>_<name>,<label>` alias row. It didn't help where VC6 inlines the helper
into the draft itself: `BMPWriteRow` into `RtBMPImageWrite`, bameshop's `_rpTriStripTunnelEdges`,
`_rpTriStripPolygonNumStripEdges` and `_rpTriStripTunnelCheckStrips` (even defined at the end of the file), and
d3d9rendst.c's five setters.
