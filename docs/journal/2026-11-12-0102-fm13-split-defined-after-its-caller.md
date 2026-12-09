# 2026-11-12: RenderWaterRectangle calls SplitWaterRectangleAlongYLine as Android does (fm13)

**Done**
- #1685: `CWaterLevel::RenderWaterRectangle` (6ec5d0) matches calling `SplitWaterRectangleAlongYLine` for its two y
  splits, with that function defined after it, as Android has it and as the original's addresses order them (6ed6d0
  after 6ec5d0). The two written-out bodies, their `SplitY` locals and the tags went; 6ed6d0 still matches.

**Learned**
- docs/symptoms/2026-11-12-0102: cl scores a call to a same-file function by its compiled cost if it was compiled
  already (706 here, with its Interpolates inlined), and as `cost78=0` if it's defined further down. Then it inlines
  the body and leaves that body's own inlines as calls, which is the original's shape.

**Left**
- `RenderHighDetailWaterRectangle` (6eb810) inlines the split the same way now, but its frame is still 0x18 bytes
  bigger (0x6ef bytes against 0x6b0): it stays a draft.
