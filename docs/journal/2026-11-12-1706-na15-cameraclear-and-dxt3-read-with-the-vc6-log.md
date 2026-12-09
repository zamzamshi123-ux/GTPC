# 2026-11-12: _rwD3D9CameraClear and _rwD3D9DecompressDXT3 explained with the logging VC6 (na15)

**Done:** after `_rwTextureOpen` (#2050), took the next closest RenderWare drafts. None matched; two have new notes in
their comments:
- `_rwD3D9CameraClear` (7f7730, 1 byte): bisected the function in place (a block at a time, then a statement at a
  time) to the swap-chain branch's viewport stores, then read both forms in the logging VC6 (#2047).
- `_rwD3D9DecompressDXT3` (81ea70, 6 bytes): read the allocator's log for its swapped row and texel counters.
- `_rwD3D9Im2DRenderOpen` (7fb480, 9) and `RwD3D9ChangeVideoMode` (7f8640, 13): claimed and read, not changed.
  Im2DRenderOpen's tail (the NULL test jumping to the success path's epilogue, edx before ecx for the Releases) is
  the SDK's d3d92drend.obj too, whose standalone `_rwD3D9Im2DRenderClose` has ecx then edx.

**Learned:**
- VC6 writes `[base + index]` with the higher-numbered live range as the base, and the numbering puts about 30 locals
  ahead of the globals' temporaries. CameraClear's `zTopRaster` lands after that block in the draft (range 72) and
  inside it with four stores fewer (range 30), which gives the original's byte (symptom 2026-11-12-1706-...).
- In DXT3, the inlined DecodeColorBlock's row counter `r` has priority -24, from being live through the switch's case
  blocks unreferenced, so C2's texel down-counter (280) is coloured first and takes esi. The original's pairing needs
  `r` about 300 higher.

**Decided:** no change to either function's code, as no form tried keeps the code and moves the numbers; the notes say
what the original needs.

**Next:** for CameraClear, a form of the swap-chain branch (or anything ahead of the camera-texture branch) with the
same code and fewer live ranges; for DXT3, a form where `r` is referenced in the case blocks.
