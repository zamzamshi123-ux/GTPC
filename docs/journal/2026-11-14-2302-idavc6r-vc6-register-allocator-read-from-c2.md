# 2026-11-14: idavc6r, VC6's register allocator read from its C2.DLL

**Done**
- Read VC6's allocator (`1073122d`) in a copy of its `C2.DLL` and named the routines (list in
  `~/.cache/gtasa-pc/ida/vc6r/NOTES.md`). The priority pass, the sorted list, the pick and the constant temporaries are
  cl 13's (symptom 2026-11-14-2301): the same costs, the same `prio` then `order` sort with a later-inserted range first
  on an exact tie, the same register order and scores. Checked on three tiny cases, whose colour logs are the same line
  for line under both compilers, and by summing the `block`/`uses`/`live` lines of two drafts, which gives each logged
  `prio`. VC6 has no x87 allocator and no `dropped` hook; a `memory` line can be a deferral to the end of the list.
- The constants: a compare with 0 is a reference of the zero's temporary only when it tests a variable (symptom
  2026-11-14-2300; `refs` on the `constant` line shows it, the same under cl 13).
- `RwD3D9ChangeVideoMode` (7f8640) matches: the Reset's result in an `hr` that the failed restore sets to `E_FAIL`,
  tested once with `FAILED(hr)`, which gives the original's `cmp eax, edi` (was 13 bytes off).
- `_rpD3D9GetVertexShader` (75eed0): note with the exact gap (index needs +2 or low -2).

**Left**
- `_rwD3D9DecompressDXT3` (81ea70): the row counter is live through the inner switch's blocks (-256) and needs about
  305 more than the texel counter; no form found. `_rwD3D9DecompressDXT5` (81edc0), `D3D9WorldSectorDefaultInstanceCallback`
  (75e5e0), `D3D9AtomicDefaultInstanceCallback` (7578c0) and `_rwD3D9RasterSetFromImage` (8001e0): unchanged; 8001e0's
  difference is where the split image and format ranges are stored, not the order of colouring.
- Seven other RenderWare drafts have a test/compare-with-zero-register hunk against their SDK objects (80e270, 7c9680,
  761170, 81f360, 7f5b10, 754e20, 759790): the new constants rule is worth trying there.

**Kit**: `~/.cache/gtasa-pc/ida/vc6r/kit/` (vc.sh, prio.py per-block priority breakdown, tv.py variant runner against an
SDK object, scan.sh over every RenderWare draft).
