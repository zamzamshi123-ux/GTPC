# 2026-11-18: fm-2992, 816a80's uvAnim read through MATFXMATERIALGETDATA

Closes #2992. `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80) now matches without any of its three FAKEMATCH
parts. The flags and both `dualData` assignments read through `matFXData`, as the fixed function dual pass
(`_rpMatFXD3D9AtomicMatFXDualPassRender`) has them. uvAnim is read again through `MATFXMATERIALGETDATA`, the same
line `_rpMatFXD3D9AtomicMatFXDefaultRender` has.

**Done**

Each variant replaced the effect-data block, from `matFXData = ...` to the `desc->numTexCoords` test. Results from
`try-func.py ... 816a80 --symbol __rpMatFXD3D9VertexShaderAtomicDualRender`:

| variant | result |
|---|---|
| v1: the fixed function pass's form, all through matFXData | 1448 bytes differ from +33 (uvAnim test dropped, matrix in eax) |
| v2: v1 with the flags through the macro | 6 bytes differ at +48 (b81's form) |
| v3: uvAnim through the macro, assigned before dualData, flags through the macro | 1377 bytes differ from +33 |
| v4: dualData first, then uvAnim through the macro, flags through the macro | **matches** |
| v5: v4 with the flags through matFXData | **matches** (kept) |
| v6: v5 with both dualData through the macro too | matches |
| v7: v4 with uvAnim before dualData | 1377 bytes differ from +33 |

**Learned**
- A fresh read of the accessor isn't forwarded into the local's later reads the way a copy of `matFXData` is. VC6
  merges the loads, but uvAnim still gets its own register up to the call, and the `uvAnim != NULL` test survives.
  That's the effect the identical-arms `?:` faked. It's now noted in the symptom file
  2026-11-17-0230-vc6-a-held-base-register-is-the-locals-own-piece-not-a-deleted-reload.md.
- With uvAnim read this way, the flags re-read (part 3) isn't needed, so all three parts came from the one read.
- v5 and v6 give the same bytes. v5 is kept because it's the sibling's text with only uvAnim's line changed.

**Gates:** `build.py` matches, `try-func.py --all` 0 failed, `build.py --nonmatching` builds, and
`report.py --summary` is unchanged.
