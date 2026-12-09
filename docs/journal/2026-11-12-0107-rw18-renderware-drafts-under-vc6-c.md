# 2026-11-12: RenderWare drafts under VC6, third batch (rw18)

**Done**
- batextur.c: `RwTexDictionaryFindNamedTexture` (7f39f0), `TextureDefaultFind` (7f53d0) and `_rwTextureClose`
  (7f3d00) match. `RwTexDictionaryDestroy` calls `RwTexDictionaryForAllTextures` as in Android, so VC6 inlines both into
  `_rwTextureClose`; `StringCompare` is back as Android's static helper; `TextureDefaultFind` is `static` again, as in
  Android and the SDK's object. FAKEMATCH #1875 for the helper's return and the texture local.
- p2define.c: `RxPipelineNodeCloneDefinition` (8059c0) matches with the flag tested after the search and one return
  through `result` (FAKEMATCH #1876 for how the flag is set). `IoSpecSearchForCluster`, which it inlines, leaves its
  draft block.

**Learned**
- docs/symptoms/2026-11-12-0107-vc6-inlines-a-function-whose-loop-is-a-call-to-an-inlined-helper.md.
- In `RxPipelineNodeCloneDefinition` the original's two `_NodeClone` calls are VC6 duplicating the call into the end
  of the inlined search loop, which it only does when the found case doesn't return on its own.

**Left**
- `RwCameraForAllAtomicsInFrustum` (7517f0): the original increments the frame counter before it reads the camera's
  extension, so `cameraExt` set after the increment gets the first loads right, but then it keeps the count in ebp and
  the camera on the stack, where VC6 keeps the camera in ebp (231 bytes, from 145). Unchanged.
- `_rwResourcesPurge` (807e50): VC6 keeps RwEngineInstance and the module offset in esi and edi from the start, the
  original reloads them where the paths join; the reads' order and the declarations' don't change it.
- `_rwMatrixIdentityError` (7f1590), `RwMatrixInvert` (7f2070) and `RpUVAnimLinearKeyFrameMulRecip` (7ccb30): x87
  scheduling and product order, as rw16 found for bavector.c; `RwMatrixInvert` also pushes edi only around the identity
  copy in the original.
