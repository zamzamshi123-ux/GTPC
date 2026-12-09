# A whole right-hand side at one column is a macro, and its brackets are scheduler nodes

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: order

**Symptom:** a block that hits the 81-instruction scheduler region limit needs a set number of extra nodes ahead of
some point, and no natural bracket supplies them. 554fe0 `CRenderer::ScanWorld` needed 24 more nodes before its last
block's `frustumTri[0].y`, so that CWorldScan::ScanWorld's pushes issue among the first stores.

**Try:** look at libGTASA's rows for those lines. When the load, the divide and the add of `frustumPoints[n].x / 50.0f
+ 60.0f` all sit at the column where the right-hand side starts, the line was a macro: a written-out expression puts
each operator at its own column. The same macro was used in GetObjectsInFrustum. Written as fully bracketed macros, in
the style of the file's own `LOD_SECTOR_TO_WORLD` (`(((x) / 50.0f) + 60.0f)` and `(((x) / 200.0f) + 15.0f)`), every
code byte of ScanWorld matched (147 -> 0). Single brackets left 52 bytes, and double brackets on the 50 form alone left
22. The other functions that use the macros still match. Before adding brackets for nodes, which would be a FAKEMATCH,
check the rows for a one-column right-hand side. That gives a natural place for them.
