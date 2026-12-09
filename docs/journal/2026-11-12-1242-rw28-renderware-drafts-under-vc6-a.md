# 2026-11-12: RenderWare drafts in src/, world/ and tool/ under VC6 (rw28, a)

**Done**
- `RpGeometryUnlock` (74c800, bageomet.c) and `RpWorldUnlock` (74f210, baworld.c, with its inlined
  WorldBuildMeshAtomicSector) match and are accepted. Both count a triangle's texture, raster and pipeline in three
  lists; the original stores a new entry at the search's index and counts apart, and declares the raster's NULL first
  in the loop body. With `textures[numTextures++]` VC6 kept a count in a register and grew the frame by 4 bytes, which
  was what rw26 and the earlier notes saw as "a zero register VC6 keeps that the original doesn't".

**Learned**
- docs/symptoms/2026-11-12-1242-vc6-an-append-at-the-search-index-and-a-null-declared-first.md

**Next**
- The other drafts in these directories, looking for source-level forms (statement shapes) rather than
  declaration order, which rw26 and zsrv's passes have already searched.
