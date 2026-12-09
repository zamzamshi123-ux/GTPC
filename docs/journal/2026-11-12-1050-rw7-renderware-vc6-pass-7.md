# rw7: RenderWare near-miss drafts, VC6 pass 7

The RW drafts pass 6 didn't reach: `_rwD3D9DecompressDXT5`/`DXT3`, the one-bone skin blends, `_rwD3D9RGBToPixel`,
`RxLockedPipeUnlock`, `RwPalQuantMatchImage`, `_rwCPUGetCPUName`, `RwStreamOpen`, `RpSkinCreate`.

Matched: `RwStreamOpen` (7ecef0: the inlined stream initialisers' results set in each case and returned once) and
`_rwCPUGetCPUName` (80d680: AMD family 6 model 4 a case of its own). Every relocation of GetCPUName paired with the
original's address and the string there; RwStreamOpen's four references checked against the original listing. Whole
files re-run with try-func after accepting.

Closer: `RwPalQuantMatchImage` 34 -> 30 instructions (GetOctAdr(srcLinePixels++) in the unpacked 32-bit loop).

Unchanged, notes at the top of their comments: DXT5 (42), DXT3 (12), Blend1Weight (45), Blend1Matrix (42),
RGBToPixel (104), RxLockedPipeUnlock (210, declarations hoisted give identical code), RpSkinCreate (28).

Tools (copied to `/home/owner/.cache/gtasa-pc/helpers/rw7/`): `vr.py` (batched text-replacement variants, optional
combinations, PROTOS for helper/macro copies, SHOW= to print one variant's diff), `uv.py` (whole-file variants scored
with one try-func per variant, reports matched functions that break), `csk3.py` (per-line coordinate search over a
macro's term order and bracket forms). The batch normaliser now maps `byte ptr ..., -1` to 255 and `sar reg` to
`sar reg, 1`, which inflated scores by ~10. uv.py must clear batch's disassembly cache between variants (same object
path every time).

Symptom: the inlined helpers' result shape (and the case split under VC6).
