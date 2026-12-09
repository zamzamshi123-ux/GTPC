# 2026-11-06: RenderWare's drafts at /d2inlS100

**Done:** compared all 103 RenderWare drafts at the new flags. `RwResourcesAllocateResEntry` matched as it was. Copying an
argument into a local matched six more: `RwRasterLockPalette`, `RpLightStreamRead`, `RwCameraStreamRead`, `addNativeTextureSize`,
`_rwPluginRegistryReadDataChunks` and `RxPipelineInsertDebugNode`. Notes that said `cl` needs `__forceinline` were checked against the
logging compiler and corrected, and `__forceinline`s that aren't needed went.

**Learned:** see symptoms. The argument's copy gets a frame that was thought to be out of reach, but the other difference in
the `ChunkInfoRead` family, which registers are saved on entry, is still open. Base and index swapped in an address
(`LockPipelineExpandData`) didn't move with `i[nodes]`.

**Decided:** the six are FAKEMATCHes under #563.

**Next:** the drafts whose only other difference is the frame are done. `RwCameraFrustumTestSphere` (3 bytes),
`RwResourcesSetArenaSize` (1), `RxPipelineNodeForAllConnectedOutputs` (5) and the two `RpWorldSector` loops (8) are the closest left.
