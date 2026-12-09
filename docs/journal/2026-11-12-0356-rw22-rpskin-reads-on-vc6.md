# 2026-11-12: rpskin.c's stream reads under VC6 (rw22)

**Done**
- `SkinGeometryRead` (7c6d20) and `SkinAtomicRead` (7c72a0) match, and so do the two statics they call,
  `SkinFindNumUsedBones` (7c70c0) and `SkinCreateSkinData` (7c7190), which were drafts only because their callers
  were. All four are accepted. What it took:
  - `SkinCreate` and `SkinFindMaxWeights` as plain statics (their `__forceinline` was for cl 13). VC6 inlines both
    everywhere and calls the two statics from them out of line, as the original does.
  - `SkinGeometryRead` tests `if (!maxWeights)`, with the old layout's arm first.
- d3d9vertexdeclaration.c's six Inst drafts are released unchanged. The original keeps `type` in ebp for every case's
  return; VC6 switches on eax and reloads it. Notes are on #341.

**Learned**
- docs/symptoms/2026-11-12-0356-vc6-a-cl13-forceinline-helper-inlines-what-the-original-calls-from-it.md

**Left**
- `RpSkinCreate` (7c75b0) is unchanged, 14 bytes (rwp2c's note).
