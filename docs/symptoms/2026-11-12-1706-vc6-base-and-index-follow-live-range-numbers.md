# VC6: an address's base and index registers follow their live ranges' numbers

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: locals

**Symptom:** the same registers, the same instructions, one byte different: `mov eax, [eax + ecx]` where the original
has `mov eax, [ecx + eax]`. Pads ahead of the function or of the globals it reads don't change it, and a copy of the
same block in another function comes out right. Seen in `_rwD3D9CameraClear` (7f7730, d3d9device.c), in the hoisted
`zRasterExt->texture` load of its camera-texture branch (`[zTopRaster + _RwD3D9RasterExtOffset]`), where
`_rwD3D9CameraBeginUpdate`'s copy of the block matches.

**Seen**, with the logging VC6 (`tools/logging-cl.py --vc6`, #2047) on the real file:

- The higher-numbered live range is the base. In the draft, `zTopRaster` is range 72 and the offset's temporary 32:
  `[eax + ecx]`. With the swap-chain branch's first four viewport stores deleted, `zTopRaster` is range 30 and the
  temporary 34: `[ecx + eax]`, the original's. Nothing else in the function changes (frame, registers, constants).
- The ranges are numbered with a first block of about 30 locals ahead of the globals' temporaries and the rest after
  them; `zTopRaster` falls inside or outside that block by how many ranges come ahead of it. Deleting one to three of
  those stores, or adding one to four stores to a global, doesn't move it; four or more deletions, or the swap-chain
  branch's viewport and Clear together, do. The constant lines are identical either way, so it isn't the mod-64
  buckets.
- In scratch models of the block alone (a camera read from the stack or kept, zRaster in eax or a register of its own,
  1-64 stores or calls ahead) it always comes out `[ecx + eax]`.

**Try:** log both forms and compare the two ranges' `id`s; the fix is a natural form with fewer (or more) live ranges
ahead of the one that should be the index, with the same code. For `_rwD3D9CameraClear` none is known yet: one
function-level viewport, the camera cast in place of `cam`, and `zTopRaster`/`zRasterExt` assigned after their
declarations leave it as it is.
