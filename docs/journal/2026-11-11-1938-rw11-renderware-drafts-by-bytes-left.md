# rw11: every RenderWare draft by how many bytes are left

`try-func.py <source> <address> --symbol <symbol> --flags /DNONMATCHING` on each of the 421 RenderWare drafts outside
batextur.c, on main after #1794's `RpBuildMeshGenerateTriStrip`. 272 of them are a different size from the
original, so their byte counts aren't comparable; the rest, smallest first, down to 12 bytes:

| Bytes | Draft | What's left |
|---|---|---|
| 0 | `ClumpLightStreamWrite` (`74aea0`) | only the name check: functions.csv calls `751e30` `RwLightStreamWrite` (the SDK's name is `RpLightStreamWrite`) |
| 1 | `RtPNGImageWrite` (`7cf600`) | `[edi + eax - 1]` base/index; also tried: 64 lines ahead of it, `trans` declared before or after `i`, the stores' order |
| 1 | `RwResourcesSetArenaSize` (`8080c0`) | two globals' registers swapped; not symbol order (64-line sweeps) |
| 2 | `_rpMeshSize` (`759090`), `RpBuildMeshGenerateTrivialTriStrip` (`759100`); 4: `PlaneSectorStreamGetSize` (`762040`) | a sum's intermediate goes to a fresh register (`lea ecx, [eax + edx*2]` / `lea eax, [ecx*4 + 0xc]`): the same allocator as the lea family (2026-11-11-1906) |
| 2 | `RpHAnimHierarchyCreate` (`7c4c30`), 3: `TriStripMarkTriUsed` (`75a250`) | a local's stack slot |
| 2 | `_rpMatFXD3D9AtomicMatFXDefaultRender` (`812ac0`) | `mov ebx, eax` scheduled before the load through it |
| 2 | `DecodeAlpha3BitLinear` (`81f0c0`) | a reload in ebx, the original's edx; not symbol order |
| 3 | `_rwD3D9ConvertToTriList`, `HAnimCopy`, `_rpUVAnimCreateConsistantMatrices`, `RwCameraFrustumTestSphere`, `RwD3D9CameraIsBBoxFullyInsideFrustum`, `_rwResHeapAlloc` | the lea family, except `HAnimCopy` (a `push ebp` scheduled after the `xor`) |
| 3 | `_ForAllNodeReqsAddOutputClustersAndBuildContinuityBitfields` (`80f690`) | the error blocks' order (decompiling.md) |
| 4 | `_rwMatrixDeterminant` (`7f1450`) | x87 operand order, 64 forms tried (its comment) |
| 5 | `RpGeometryTransform`, `RwIm3DSetTransformPipeline`, `RwD3D9CameraIsSphereFullyInsideFrustum`, `RxPipelineNodeForAllConnectedOutputs` | |
| 6 | `D3D9WorldSectorDefaultLightingCallback` (lea family), `RwV2dNormalize`, `_rwImageOpen`, `_TraceClusterScopes` | |
| 7 | `RtAnimInterpolatorCopy`, `MallocWrapper` | |
| 8 | `RpWorldSectorForAllAtomics`, `RpWorldSectorForAllCollisionAtomics` (lea family), `RpHAnimKeyFrameAdd`, `RwFreeListForAllUsed` | |
| 9-12 | `PipelineCalcNumUniqueClusters`, `LockPipelineExpandData`, `RpMatFXMaterialSetEffects`, `_rwV3dNormalize`, `_rwFrameListStreamGetSize`, `_rpD3D9RemoveDynamicGeometry`, `TriStripFollow`, `BMPImageSetSpan` | |

Rows with nothing in the last column weren't looked at here; their comments say what earlier agents found.
