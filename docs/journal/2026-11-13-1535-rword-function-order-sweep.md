# 2026-11-13: RenderWare drafts against the binary's function order (rword)

**Done:** swept the 35 RenderWare files that have drafts for #2285's lever, where a same-file callee defined above its
caller changes the caller's VC6 allocation. No draft changed. Notes were added to `_rwD3D9RWSetRenderState` (7fe420),
the four skind3d9generic.c blends (7c9da0, 7ca240, 7ca330, 7ca410) and palquant.c's four drafts (80af60, 80b5d0,
80b730, 80bf20).
- For 24 files the compiled object's function order is already the binary's. So VC6 compiles them in the original's
  order, and no definition move can work through this lever. That covers the ten allocator-only drafts from #2232,
  #2241, #2262 and #2280 (7c9680, 8099f0, 75e310, 80e020, 7f5b10, 80e270, 763310, 81edc0, 7578c0, 75e5e0).
- d3d9rendst.c: the five setters after 7fe420 in the binary are statics VC6 emitted after their first caller. Defined
  below the draft as externs they change nothing (1240 bytes). As statics they're inlined, the same code above or below
  (1056).
- skind3d9generic.c: the blends don't call the two transposes the original places after them. Moving those below
  leaves all four blends' bytes as they were.
- palquant.c: three moves give the binary's order exactly (LeafAddPixel ahead of AllocateToLeaf, RepresentativeColor
  ahead of assignindex, CountLeafs after CalcNodeWeights). Every function keeps its bytes. The moves aren't kept.
- d3d9device.c (7f7730, 7f8640) and bageomet.c (74ca90): every callee whose order differs is compiled on the same side
  of the draft in both orders, so these weren't tried.

**Learned:** VC6 emits a non-static where it's defined. It emits a static that nothing has referenced yet after the
first function that references it, depth first in definition order (symptom 2026-11-13-1535). So a static's place
in the binary doesn't give its definition's place directly. Compare the object's `ty 20` symbol order with the
addresses instead (helpers/rword/objord.py). An inlined static's position didn't matter in the one case tried.

**Next:** these files' orders differ and weren't tried here because of claims:
- bameshop.c: the original's emission order means TriStripJoin was defined after TriStripStripTris (759790). Ours
  compiles Join first. StripTris doesn't call Join, so a change there is unlikely.
- baclump.c (RpClumpClone 749f70, rwblk's; RpClumpStreamRead 74b420): the original compiles Clone before RpClumpCreate,
  RpClumpDestroy and the RpClumpAdd* functions. Ours compiles it last in the file.
- effectPipesD3D9.c: CalculatePerturbedUVs (8149e0) comes after its caller `_rpMatFXD3D9AtomicMatFXBumpMapRender` in
  the original.
- d3d9convrt.c: `_rwD3D9ImageFindFormat` (7ffff0) comes after its caller `_rwD3D9ImageFindRasterFormat` in the
  original.
