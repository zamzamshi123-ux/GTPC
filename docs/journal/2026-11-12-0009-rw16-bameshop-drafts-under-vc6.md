# 2026-11-12: two bameshop drafts under VC6 (rw16)

**Done**
- `RpTriStripDefaultCost` (75b500) matches as it was, with `_rpTriStripPolygonSharedVertex4` compiled in the matching
  build, as #1839 found it needed. `_rpTriStripMeshCreate` (75c660) matches with `_rpTriStripPolygonSharedVertices`
  compiled there too, the vertex count's maximum tested as `vertIndex[j] > numVertices` and `nextEdge` set straight after
  the edges' `RwMalloc` (both FAKEMATCH #1854, as Android has the other order). Both helpers are statics with no address
  of their own, which the original inlines; each now sits in a gap of its own between the file's draft blocks, unchanged.

**Learned**
- A draft that VC6 matches under `/DNONMATCHING` but not by address in the matching build often inlines a static helper
  that only exists in a draft block; giving the helper's body to the matching build is enough
  (docs/symptoms/2026-11-11-2306-a-files-listing-compiles-its-drafts-with-nonmatching.md).

**Left**
- The rest of bameshop.c's drafts: nrw1 holds `TriStripJoin` and `_rpTriStripGetStrip`; the others are more than 80
  bytes off under VC6.
