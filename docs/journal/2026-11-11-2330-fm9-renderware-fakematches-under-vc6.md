# 2026-11-11: fm9, RenderWare FAKEMATCH tags under VC6

**Done**
- Went through the FAKEMATCH tags on matched functions in the RenderWare files built with VC6 (#1832), not those on
  `config/renderware-cl13.txt` and not the drafts, trying the plain form of each with VC6. 26 tags come off: #563 (five
  argument copies), #642, #674, #521 (two loops), #440 (the two matched loops), #967 (D3D9lights.c, wrldpipe.c and
  `LastMaterialFlags`), #1055 (the caps statics and the redundant `NULL`), #649, #763, #473 (`RpWorldRemoveAtomic`,
  `RpWorldRemoveLight`, and a stale tag on `WorldAttachAtomicSphere`), #822 (`_ReqSearch4Cluster`'s local) and #1788.
  #458's tag in bacamera.c no longer covers `CameraUpdateZShiftScale`, now static. #642, #674, #521, #649, #763, #1055
  and #1788 have no tag left.
- #1839 (rw14) had already taken back #458's p2heap and babinary helpers, #821's `splitBlock`, #501, #805, #1771 and
  #685 while this was under way; this branch was rebased onto it.

**Learned**
- See docs/symptoms/2026-11-11-2330-vc6-needs-no-argument-copies-do-whiles-or-extern-file-statics.md. VC6 reuses an
  argument's slot by itself, keeps constant-count loops as loops, reloads file statics as the SDK's objects need, and
  inlines a plain function wherever it's defined in the file. It still doesn't inline `_rwD3D9LightDirectionalEnable`
  without `__forceinline`.
- Most of what's left is a helper that's static in the SDK's object but only drafts call it, so the matching build
  would drop it (#475, #457, #794, #850, #1649, #822's list, #495, d3d9rendst.c's setters): those come off as their
  callers are accepted. `ReallocAndFixupSuperBlock` (p2define.c) matches as a static in the draft build.

**Next**
- Once the drafts calling them are accepted, make #475, #457, #794, #850, #1649, #822, #495 and #1032's
  `D3D9VertexElementSortCB` helpers static.
