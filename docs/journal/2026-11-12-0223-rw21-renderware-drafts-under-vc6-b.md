# 2026-11-12: RenderWare drafts under VC6, second batch (rw21)

**Done**
- rtanim.c: `RtAnimAnimationMakeDelta` (7cdb00) matches with its key frame walk as `while (TRUE)` where Android has
  `for (;;)`.
- bameshop.c: `_rpTriListMeshGenerate` (75d530) matches with the material count's test `>= 2` where Android has `> 1`,
  as nrw4 found for `TriStripMeshGenerate`.
- rtslerp.c: `RtSlerpGetMatrix` (7ebf40) from 666 bytes off to 151: a return in each end's branch, and the position
  interpolated component by component.

**Learned**
- docs/symptoms/2026-11-12-0217-vc6-rotates-a-for-ever-loop-but-not-while-true.md

**Left**
- `RtSlerpGetMatrix`: the original loads the angle and multiplies by nDelta after the rotate's first pushes; VC6 loads
  nDelta before them in every form tried.
- `RwStreamOpen` (7ecef0): registers of the inlined `_rwStreamInitialize`; what was tried is in its comment.
- `RpGeometrySortByMaterial` (75dae0) and so `SortVertsByMaterialCB` (75e230): 1,635 bytes of registers; not worked.
- `RtBMPImageWrite` (7ce990) and `RtBMPImageRead` (7cdf60): the original's header locals each have a slot of their own
  (a 0x30 frame), which needs the functions restructured; not worked.
