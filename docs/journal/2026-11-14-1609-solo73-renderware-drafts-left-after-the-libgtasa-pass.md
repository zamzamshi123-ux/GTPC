# 2026-11-14: solo73, the RenderWare drafts left after the libGTASA pass

**Done**
- Notes only. `_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0): the `node`/`ltm` loop locals of libGTASA's sibling
  `_rpSkinPrepareAtomicMatrix` (x86matbl.cpp's DWARF) make it worse, 65 -> 110. `RwPalQuantResolvePalette` (80af60):
  libGTASA's version is another algorithm, so its rows don't apply.
- Read, no change: 752320, 81ea70, 816a80, 7f5b10 and 7ffff0. What's left in each is VC6's allocator or commute
  ranks, as their notes say. None has a DWARF (D3D9 driver and plugin code isn't in libGTASA).

**Learned**
- Of the RenderWare drafts, only 749f70, 74ca90, 75b780, 763310, 801c30, 805f40, 80f0d0, 80af60 and the inlined
  TriStripStripTris (759790) have a counterpart in libGTASA. zsrv's agents have read all of them but 759790, and
  several are later revisions there.

**Next**
- 749f70 and 80f0d0 once zsrv's passes are over 12 hours old: their libGTASA DWARF has `[abstract only]` locals
  (749f70's callback has cloneStatus) worth checking against the drafts' text.
