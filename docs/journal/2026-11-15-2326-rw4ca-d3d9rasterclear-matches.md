# 2026-11-15: D3D9RasterClearGeneric matches with a re-read raster local (rw4ca)

**Done:** 4caea0 `D3D9RasterClearGeneric` (d3d9raster.c, cl 13 as game code) matches, tagged FAKEMATCH (#2726). On
top of #2717's three levers (a goto to the zbuffer case's `return TRUE`, x/y per depth branch, a volatile pixels read
at the unlock), the target is a `raster` local copied after the lock and read again from the global after the
palette search (symptom 2026-11-15-2326); minDistance and index are set after the parent walk, which fixed the last
scheduling hunk; and the numbering pad for RASTEREXTFROMRASTER's add order is now two unused locals (0 and 1 leave a
1-byte difference, 2-4 match). Removing the goto, the volatile read or the re-read each breaks it (25, 62, 87
sequence lines).

**How:** the colour log with ida/constsplit's splithook showed the global's range at weight 4 dropped in pass 1 and
its pieces at -2..-6, the last one cut at region kills in the inner loops; a local has variable weight.
