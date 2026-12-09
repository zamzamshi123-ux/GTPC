# RenderWare under VC6, pass 6 (rw6a)

Half of the 95 RenderWare drafts left after #1950/#1959 (list rw6pa), closest first, by whole-statement variants
(#1959's batch compiler, and one compile per variant for functions with inlined statics).

Matched (2): `RtAnimInterpolatorSubAnimTime` (triggered starts FALSE and takes its first test with `|=`, plus the SDK's
RtAnimKeyFrameInterpolateMacro for the key frames) and `_rpD3D9VertexShaderCacheOpen` (the version chain only sets
D3D9UseVersion; the constants' limit is set once after it under `if (D3D9UseVersion)`). Symptom file
`*-vc6-flag-or-assigned-and-tail-under-a-later-test.md`.

Closer: `WorldCameraSync` 47 -> 34 instructions (side test turned round so the right-subtree arm comes first). Seen but
not kept: `HeapFreeBlocksNewEntry` gets the original's registers with `&heap->freeBlocks[heap->entriesUsed++]` at the end
but then reloads the pointer (4); the same `|=` start takes `RtAnimInterpolatorAddAnimTime` (rw6pb's list) from 6 to 2.

Not solved, notes at the top of their comments: `_rwD3D9CameraClear` (1 byte, base/index), `_assignindex` (2 lea
base/index swaps), `_rwD3D9Im2DRenderOpen` (inlined Close's registers and epilogue), `ImageResampleGetSpan` (nArea kept
on the x87 stack), `CameraBuildPerspClipPlanes`, `CameraSync` and `CameraBuildParallelViewMatrix` (x87 scheduling),
`VectorMultPoints` (pointer steps scheduled into the body), `HeapFreeBlocksNewEntry`. Looked at without a change:
`RwFreeListForAllUsed`, `FrameSyncHierarchyRecurseNoLTM`, `_rpD3D9GetVertexShader`, `_rpWorldPipelineOpen`,
`RpGeometryCreate`, `PlaneSectorStreamRead`.

Register-only swaps between esi and edi (HeapFreeBlocksNewEntry, GetVertexShader, FrameSyncHierarchyRecurseNoLTM) don't
respond to declaration or statement order in batches of thousands of forms; HeapFreeBlocksNewEntry's do respond to which
pointer the last statement indexes, so the choice follows live ranges at the end of the function rather than order.
