# 2026-11-13: rwsdk3, nine RenderWare drafts and 7ee740 against the SDK's own objects

**Done**
- Checked each draft's SDK object against the exe first. Every "sdk-vs-exe > 0" in helpers/sdk/triage.txt (7f8640 11,
  75eed0 3, 752320 26, 7c8060 5, 81edc0 4, 7578c0 1) is relocation operands/addends or the jump table or data after the
  code: the SDK objects are the exe's code for all of them, so they're exact targets.
- `_rpD3D9VertexDeclarationInstWeights` (752320): 40 -> 4 lines off the SDK object with one bracket round D3DCOLOR's
  `src->y * 255.0f` (a probe bracket, kept in the draft and labelled as such). UBYTE4N's remainder is then the SDK
  object's; D3DCOLOR's still subtracts dst[0] before dst[1] (symptom 2026-11-13-2240).
- `D3D9AtomicDefaultInstanceCallback` (7578c0): the managed buffer's creation first, as in the SDK object, with the
  stream's kind worked out into a `managed` flag and tested again (#2294's form): 264 -> 253 lines, 103 -> 90 masked,
  call list now the SDK object's. Every single-test form keeps the dynamic arm first.
- Notes only, code unchanged: 7f8640 (5 lines, the first Reset's zero register), 75eed0 (the esi/edi swap; the cache
  miss handled inside the search's if is worse), 7c8060 (two states by which of rle/n VC6 numbers first),
  7ffff0 (the palette arm keeps width/palette/height as frame variables in the SDK object; VC6 propagates them here),
  75e5e0 (vbSize/offset pair, five reference levers), 81edc0 (allocator, like DXT3), the skin blends (term order by
  [tv<n>+0] ranks: written-out macros with per-product brackets reach 42 -> 14 for Blend1Matrix and 45 -> 28 for
  Blend1Weight; not kept), 7ee740 (planes 2 and 3 rank by temporaries 80 apart, so nodes ahead of plane 2 can't fix
  plane 3 without breaking plane 2).

**Learned**
- In a switch, a float bracket in one case renumbers the address temporaries of OTHER cases, earlier ones included, and
  bracket sites fall into classes that shift every temporary the same way: search the classes jointly and read each
  case's last `commute` line (symptom 2026-11-13-2240).
- The skin blends are commute (term-order) cases, not scheduling ones: their integer instructions already sit where the
  SDK object has them.

**Next**
- 752320: find a natural source of the D3DCOLOR case's one remaining temporary shift (dst+1 wants 1 mod 4, dst[0] 0).
- 7ee740: a node source between plane 2's distance and plane 3's that doesn't move plane 3's own schedule.
- Helpers (worktree build/sw/py/): var.sh (one variant), brs.py (product of text alternatives, COMBOS= list, PAT= prints
  the last matching log lines), cd.py/cd1w.py (per-product bracket descent for the one-bone blends).
