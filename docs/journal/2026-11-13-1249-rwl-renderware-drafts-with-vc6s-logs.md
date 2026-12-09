# 2026-11-13: rwl, RenderWare drafts with VC6's logging compiler

Task: the remaining RenderWare drafts, closest first (helpers/draft-scores.py), each logged with VC6's logging compiler
and its first difference put down to a stage: inline budget, allocator priority, constant temporaries or other. Claimed
on #337, #341, #346, #350, #359, #362, #364, #366, #373, #380; skipped what rw2/rw3 had claimed in the last six hours.

**Done**
- No new match. Inliner arithmetic on three drafts:
  - TextureDefaultRead (7f40f0): the log put the original's call to RwTextureSetMaskName for `""` at
    TextureDefaultNormalRead 480 or more (463 here); tests written out (482) gave the call. tri4's #2232 closed the same
    gap with Android's rwstrncpyChecked (block locals from the DWARF) while this was in progress, so that change was
    reverted in favour of main's.
  - RpClumpStreamRead (74b420): read against the asm, the frame set as soon as the frame list is read, the frame list and
    clump destroyed when the geometry list's chunk is missing, and GeometryListStreamRead counting numGeoms up and freeing
    the list when a geometry fails; its first ~300 instructions are now the original's (aligned diff 492 -> 267).
  - RpTriStripMeshTunnel (75b780): the size ranges the original's helpers must have (comment).
- Comments recording what the log shows: RpClumpClone, RwD3D9ChangeVideoMode (a constant temporary's range, not a
  priority), assignindex (lea base = higher range number), _rwD3D9Im2DRenderOpen and RwFreeListForAllUsed (no logged
  stage), BuildMeshGenerateExhaustiveTriStrip (VC6 cancels the original's `(F + start + 1) - start` in 12 forms),
  RpSkinCreate.
- Symptom 2026-11-13-1249-vc6-a-call-the-original-makes-*.

**Learned**
- `callcmp.py` over the RenderWare drafts finds the inline-budget ones at once (6 of 62 drafts had call differences;
  three are the budget, the rest an extra RWERROR site). The log's numbers then give the exact size gap, and the
  thresholds held to the unit.
- Of the closest drafts, most first differences are stages VC6's log doesn't cover: x87 operand order (7f1d00, 7ee740,
  7f2160, 7ee5a0, 753b60), reassociation (801e90), reload order (749f70), local scratch registers (7fb480), block layout
  (806de0).
- Two drafts (RpClumpStreamRead, RpSkinCreate) share an unexplained shape: the original tests the address of a local
  that an inlined helper returns or tests (`lea eax, [esp+N]; test eax, eax`), and VC6 folds it in every form tried,
  including scratch tests.

**Left**
- RpClumpStreamRead: the unfolded `&gl` test, then the GeometryListDeinitialize budget (16 more size, or 32 less in
  GeometryListStreamRead).
- RpTriStripMeshTunnel: about 40 more size in _rpTriStripTunnelFind or _rpTriStripTunnelValid.
