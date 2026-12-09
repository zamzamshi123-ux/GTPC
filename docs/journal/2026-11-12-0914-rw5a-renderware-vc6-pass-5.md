# RenderWare under VC6, pass 5 (rw5a)

Half of the 102 RenderWare drafts left on main on 2026-11-12 (list rw5pa), closest first.

Matched (6): `_TriStripMeshGenerate` (meshEl stepped before the RwFree, lastMat set before numMats++),
`_rpTriStripMeshCreateOutput` (polygons left uninitialised, indices copied at fixed offsets then stepped, winding tested
before curr), `RpTriStripMeshQuick` (adjList initialised list by list, edge stepped to next before use, bestDir before
bestLength, curr before prev, `polygon != edge->poly1` in the inlined adjacency count), `RwStreamSkip` (the file case's
result in a local returned once), `_rwResourcesPurge` (the free list initialised again in each arm, the used list read
first) and `RpUVAnimLinearKeyFrameMulRecip` (uvOrig copied first, `uvInv[3] = uvInv[2] = ...`).

Closer: `RtAnimInterpolatorAddAnimTime` 31 -> 6 instructions (triggered and looped initialised where declared),
`BuildMeshGenerateExhaustiveTriStrip` 67 -> 47 (TriStripMeshGenerate's fixes), `TriStripStripTris` 186 -> 124
(`>= 2` edge tests, currentAttempt from a ?: at the top of each pass), `_rpD3D9VertexDeclarationInstWeights` 55 -> 39
(SHORT4N/USHORT4N remainders stored last).

What worked: whole-statement changes (order, placement, initialisation, one return), found by compiling hundreds of
whole-function variants per try-func run and scoring each from the object. Expression-level searches (brackets, term
and operand order) found nothing new: MatrixMultiply, the camera view matrices' dot products, RwFreeListForAllUsed's sum
and the skin blends don't react to them. Batching changes VC6's inlining of static helpers, so functions that call them
were tried one variant per compile (symptom 0913).

Not solved, notes added at the top of their comments: `_rwD3D9CameraClear` (base/index of one load),
`RwFreeListForAllUsed`, `_rwD3D9Im2DRenderOpen`, `MatrixMultiply`, `FrameSyncHierarchyRecurseNoLTM`, `SortPolygons`,
`CameraBuildParallelViewMatrix`.
