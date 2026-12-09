# rw9: RenderWare drafts sorted by what's left, and seven of them matched

Listed every RenderWare draft with tools/report.py's `draft_scores` (440 of them) and read each one's comment, to sort
them into the documented 9044 families and everything else. The list is at the end, so it needn't be done again.

## Matched

- baframe.c (#361): `_rwFrameInternalDeInit` (`7f0470`), `RwFrameDestroy` (`7f05a0`), `RwFrameDeInit` (`7f06f0`),
  `RwFrameAddChildNoUpdate` (`7f09c0`), `RwFrameAddChild` (`7f0b00`) and `RwFrameRemoveChild` (`7f0cd0`). Their old
  comment said they all differed by one byte in `rwFrameRemoveChildMacro`'s loop; that was so for two of them. The loop as
  a `for` with its step in the header fixed it (2026-11-11-1712-a-list-walk-that-loads-through-the-copy-is-a-for-loop).
  The two AddChild functions also needed the root in a local, as `rwSetHierarchyRoot(child, parent->root)`'s argument
  would be. Destroy and DeInit inline `_rwFrameInternalDeInit`, which cl scores early=297 (limit 105): `__forceinline`,
  FAKEMATCH #1752.
- d3d9device.c (#341): `D3D9DeviceReleaseVideoMemory` (`7f7f70`). It differed only by inlining `D3D9ClearCacheMatrix`
  (early=140): that one is now `__forceinline` and external, and ReleaseVideoMemory external as only drafts call it,
  FAKEMATCH #1755. `RwD3D9GetCurrentD3DDevice` now inlines it too, but it keeps its 0 in ebx where the original uses eax.

## A quick test for inlining drafts

`try-func.py ... --flags '/DNONMATCHING /d2inlS300'` on the "inlining" drafts below says which differ by nothing but
an inlining choice. Of 19 tried, only D3D9DeviceReleaseVideoMemory and RwFrameDestroy matched that way.
RwD3D9ChangeMultiSamplingLevels came within 22 bytes (register order round the saved old levels), and
ClumpTidyDestroyClump within 8. The rest have more left. The logging compiler (rw9/lc.sh in the scratchpad shows how to
run it on a RenderWare file) gives `RwD3D9EngineSetMultiSamplingLevels` early=132 and `_rwD3D9TestState` early=414 at
their draft callers.

## Every RenderWare draft by what its comment says is left

Sorted by keywords in each draft's comment, so check the comment before relying on a row. Highest score first in each
group. "9044" groups are the documented families: frame size and dead argument slots, pushes sunk past an early return,
per-return epilogues and tails it won't merge, the bitfield decrement, a case sharing default. The "other" groups are
what's left: most say the SDK's own object has the game's bytes, so it's the 9044 compiler's code generation too, but
not one of the families.

**other: inlining** (48)

`80f970` TraceClusterScopes, `7f5840` rwD3D9DynamicVertexBufferRelease, `8030c0` ImagePathForAllFullNames, `809550` rwFrameSyncDirty, `7f8a90` RwD3D9ChangeMultiSamplingLevels, `75a960` BuildMeshGenerateExhaustiveTriStrip, `74d190` RpGeometryStreamRead, `7f1d00` RwMatrixRotateOneMinusCosineSine, `80fc30` ForAllNodesWriteClusterAllocations, `7f5d20` rwD3D9VertexBufferManagerClose, `7efac0` RwIm3DSetTransformPipeline, `7f2720` RwMatrixQueryRotate, `7f5f70` D3D9System, `809d10` RxHeapRealloc, `7ee5a0` CameraSync, `75dae0` RpGeometrySortByMaterial, `7498e0` RpClumpGetNumAtomics, `805f40` RxLockedPipeUnlock, `820a10` RwD3D9DDSTextureRead, `7ed3d0` RwStreamWriteReal, `74a310` RpClumpDestroy, `74aa10` RpClumpStreamWrite, `75b780` RpTriStripMeshTunnel, `7f40f0` TextureDefaultRead, `80af60` RwPalQuantResolvePalette, `7ed0f0` rwStreamReadChunkHeader, `801390` D3D9Raster24_32LinearSetFromImage, `7cd160` RtAnimAnimationWrite, `80e020` rwD3D9Im3DRenderOpen, `7f0250` RwFrameCloneHierarchy, `7fd100` rwD3D9RenderStateReset, `811ed0` RpMatFXMaterialSetupEnvMap, `749f70` RpClumpClone, `802af0` RwImageApplyMask, `810d20` MatFXMaterialCopy, `74bcc0` DestroyClumpAtomic, `7effb0` rwFrameCloneAndLinkClones, `7f9d50` RwD3D9GetCurrentD3DDevice, `7cdb00` RtAnimAnimationMakeDelta, `7f01a0` rwFramePurgeClone, `7f8300` rwD3D9BeginScene, `7fcac0` rwD3D9RenderStateOpen, `7ecef0` RwStreamOpen, `7f53d0` TextureDefaultFind, `7cdcb0` RtAnimInterpolatorCreateSubInterpolator, `7ccf30` RtAnimAnimationRead, `7496a0` ClumpTidyDestroyAtomic, `749520` ClumpTidyDestroyClump

**other: load order / registers** (85)

`80f690` ForAllNodeReqsAddOutputClustersAndBuildContinuityBitfields, `75c380` RpBuildMeshGenerateTriStrip, `8080c0` RwResourcesSetArenaSize, `8098b0` RxHeapFree, `812ac0` rpMatFXD3D9AtomicMatFXDefaultRender, `7ce5d0` BMPImageSetSpan, `756830` rwD3D9ConvertToTriList, `74c4e0` RpGeometryRemoveMorphTarget, `7f3ea0` rwTextureOpen, `75e570` D3D9WorldSectorDefaultLightingCallback, `74aea0` ClumpLightStreamWrite, `7510a0` RpWorldSectorForAllAtomics, `751140` RpWorldSectorForAllCollisionAtomics, `7cdcf0` RtAnimInterpolatorBlendSubInterpolator, `7cbd80` rpUVAnimCreateConsistantMatrices, `7f4690` TextureImageReadAndSize, `7f3aa0` RwTextureGenerateMipmapName, `7f1200` RwFrameForAllObjects, `759100` RpBuildMeshGenerateTrivialTriStrip, `764c60` rwD3D9VSGetWorldNormalizedTransposeMatrix, `7ee2d0` RwCameraFrustumTestSphere, `7f3170` RwEngineInit, `759640` SortPolygons, `7491f0` rpAtomicResyncInterpolatedSphere, `750460` WorldCameraEndUpdate, `7fad90` RwD3D9CameraIsBBoxFullyInsideFrustum, `7f5a00` RwD3D9DynamicVertexBufferCreate, `803bc0` RwImageStreamRead, `7f5500` RwD3D9CreateVertexBuffer, `7f99b0` rwD3D9RasterShowRaster, `761e00` rpReadSectRights, `80dd90` rwCPUGetOSName, `7f22c0` RwMatrixScale, `7f2f00` RwEngineClose, `7cd730` RtAnimInterpolatorCopy, `7cefe0` RtDictFindNamedEntry, `80f570` PropDownElimPath, `749330` RpAtomicGetWorldBoundingSphere, `760cf0` rpD3D9VertexShaderCacheOpen, `7647b0` rwD3D9VSGetInverseWorldMatrix, `7f2e20` RwEngineStop, `7c9680` rpD3D9SkinAtomicCreateVertexBuffer, `7fff00` rwD3D9ImageFindRasterFormat, `7fd810` rwD3D9RWGetRenderState, `750430` WorldCameraBeginUpdate, `7575f0` D3D9AtomicAllInOneNode, `808ef0` RwCameraChunkInfoRead, `74fc00` RpWorldForAllLights, `7f1450` rwMatrixDeterminant, `810770` rpMatFXStreamReadTexture, `7fad30` RwD3D9CameraIsSphereFullyInsideFrustum, `8058f0` StalacMiteAlloc, `7c7b90` rwSkinD3D9AtomicAllInOneNode, `7f2e70` RwEngineStart, `75bd80` RpTriStripMeshQuick, `7cb6a0` rpSkinIntelx86MatrixBlend, `751060` RpAtomicForAllWorldSectors, `749c50` RpAtomicCreate, `764a70` rwD3D9VSGetWorldNormalizedMultiplyTransposeMatrix, `75c9d0` rpTriStripMeshCreateOutput, `800a10` D3D9ConvR8G8B8A8ToA8R3G3B2, `800a40` D3D9ConvR8G8B8A8ToR4G4B4, `7f4ae0` TextureDefaultMipmapRead, `805890` StalacTiteAlloc, `7ca410` rpD3D9SkinGenericMatrixBlend2Weights, `759790` TriStripStripTris, `7efb10` RwIm3DSetRenderPipeline, `764960` rwD3D9VSGetWorldMultiplyTransposeMatrix, `81edc0` rwD3D9DecompressDXT5, `7ce990` RtBMPImageWrite, `7f1590` rwMatrixIdentityError, `7649d0` rwD3D9VSGetWorldViewMultiplyTransposeMatrix, `764b50` rwD3D9VSGetWorldNormalizedViewMultiplyTransposeMatrix, `7c90d0` rpD3D9SkinGeometryReinstance, `7f5b10` RwD3D9DynamicVertexBufferLock, `7517f0` RwCameraForAllAtomicsInFrustum, `7f3490` MallocWrapper, `75e310` rpWorldPipelineOpen, `80b730` addvolume, `800b70` D3D9ConvR8G8B8A8ToL8, `7eede0` CameraBuildParallelClipPlanes, `7f5800` rwD3D9DynamicVertexBufferManagerForceDiscard, `800c20` D3D9ConvR8G8B8A8ToL16, `8009d0` D3D9ConvR8G8B8A8ToA4R4G4B4, `800bd0` D3D9ConvR8G8B8A8ToA8L8

**other: no comment found by the script (read the source)** (9)

`75a370` TriStripFollow, `7cef00` rtDictSchemaInitDict, `7f44c0` PalettizeMipmaps, `75d240` rpTriStripGetStrip, `7c4a00` HAnimRead, `7c48d0` HAnimWrite, `75c290` rpTriStripEdgeFindNext, `7cbc20` UVAnimRead, `7cbb70` UVAnimWrite

**other: static calling convention** (4)

`75a090` TriStripBinEntryArrayCreate, `8019b0` FreeListCreate, `7f6cb0` D3D9SetPresentParameters, `7c7190` SkinCreateSkinData

**other: structure / block layout / branchless** (33)

`81f0c0` DecodeAlpha3BitLinear, `8067b0` PipelineTopSort, `8065e0` LockPipelineExpandData, `7c4830` HAnimCopy, `7c4c30` RpHAnimHierarchyCreate, `7511e0` RpWorldSectorForAllLights, `8100c0` rwResHeapAlloc, `75a660` TriStripJoin, `80dd00` rwCPUHave3DNow, `7f98d0` rwD3D9CameraEndUpdate, `75d530` rpTriListMeshGenerate, `7cd5a0` RtAnimInterpolatorSetCurrentAnim, `7fa660` RwD3D9SetLight, `7522f0` rpD3D9VertexDeclarationGetStride, `7fa520` RwD3D9SetTransformWorld, `80e270` rxD3D9SubmitNode, `7f2c30` RwEngineGetSubSystemInfo, `7f2cf0` RwEngineGetVideoModeInfo, `8099f0` HeapFreeBlocksNewEntry, `80a510` rwStringStreamFindAndRead, `7f8640` RwD3D9ChangeVideoMode, `7ffff0` rwD3D9ImageFindFormat, `7cccd0` AnimOpen, `809780` FrameSyncHierarchyRecurseNoLTM, `7ffc70` D3D9ConvA1R5G5B5ToR8G8B8A8, `756710` rwD3D9MeshGetNumVerticesMinIndex, `7cbb30` UVAnimCopy, `75c660` rpTriStripMeshCreate, `8059c0` RxPipelineNodeCloneDefinition, `7fa390` RwD3D9SetTransform, `7faa30` RwD3D9CreateVertexDeclaration, `7fa090` rwD3D9SetStreams, `800c80` D3D9RasterPalletizedSetFromImage

**other: x87 operand / sum order** (34)

`7c60c0` RpHAnimKeyFrameBlend, `801e90` RwFreeListForAllUsed, `7ed9b0` RwV3dNormalize, `7c5ca0` RpHAnimKeyFrameInterpolate, `7edc60` RwV2dNormalize, `7ec220` RtQuatSetupSlerpCache, `7eb7c0` RtQuatRotate, `7ec5e0` RtQuatSetupSlerpArgandCache, `759090` rpMeshSize, `7f1fd0` RwMatrixRotate, `7c6720` RpHAnimKeyFrameAdd, `7c65c0` RpHAnimKeyFrameMulRecip, `7f2450` RwMatrixTranslate, `7f14a0` rwMatrixOrthogonalError, `7ed910` rwV3dNormalize, `75e5e0` D3D9WorldSectorDefaultInstanceCallback, `7cd760` RtAnimInterpolatorSubAnimTime, `7f12f0` MatrixMultiply, `75eed0` rpD3D9GetVertexShader, `7ca330` rpD3D9SkinGenericMatrixBlend1Matrix, `7ca240` rpD3D9SkinGenericMatrixBlend1Weight, `7ca6c0` rwD3D9MatrixMultiplyTranspose, `7ccb30` RpUVAnimLinearKeyFrameMulRecip, `7ef1f0` CameraBuildParallelViewMatrix, `7ed880` VectorMultVector, `7cd8d0` RtAnimInterpolatorAddAnimTime, `7ed730` VectorMultPoint, `803fe0` RwImageSetGamma, `754e20` rpD3D9VertexDeclarationInstTangent, `7ed7d0` VectorMultVectors, `7ed670` VectorMultPoints, `7ebbb0` RtQuatTransformVectors, `7ee740` CameraBuildPerspClipPlanes, `7c9da0` rpD3D9SkinGenericMatrixBlend

**9044: bitfield decrement** (2)

`75ea00` rxD3D9VertexShaderWorldSectorAllInOneNode, `80f0d0` rxChaseDependencies

**9044: frame / argument slot** (59)

`816a80` rpMatFXD3D9VertexShaderAtomicDualRender, `7cf600` RtPNGImageWrite, `751ae0` RpLightGetConeAngle, `8172f0` rpMatFXD3D9VertexShaderAtomicBumpMapRender, `805950` PipelineCalcNumUniqueClusters, `75a250` TriStripMarkTriUsed, `756df0` rxD3D9DefaultRenderCallback, `7507e0` WorldAtomicSync, `74a770` GeometryListInitialize, `815c20` rwD3D9AtomicMatFXRenderCallback, `74ca90` RpGeometryCreate, `80ad90` LeafAddPixel, `750ac0` WorldLightSync, `814460` rpMatFXD3D9AtomicMatFXBumpMapRender, `7f7730` rwD3D9CameraClear, `80ee30` rxEmbeddedPacketBetweenPipelines, `7c6540` RpHAnimKeyFrameStreamWrite, `8001e0` rwD3D9RasterSetFromImage, `74dd30` RpMaterialStreamRead, `803790` ImageStraightCopy, `760df0` rxD3D9VertexShaderDefaultBeginCallBack, `7c88b0` rpSkinGeometryNativeRead, `7eba80` RtQuatQueryRotate, `7555e0` rpD3D9VertexDeclarationUnInstV2d, `7591d0` TriStripMeshGenerate, `7f2160` MatrixInvertGeneric, `756960` rxD3D9Instance, `7fbb00` rwD3D9Im2DRenderPrimitive, `804c30` RwTexDictionaryStreamRead, `7f39f0` RwTexDictionaryFindNamedTexture, `7ed2d0` RwStreamFindChunk, `7ed590` RwStreamReadChunkHeaderInfo, `816310` rpMatFXD3D9VertexShaderAtomicEnvRender, `74d750` rpGeometryChunkInfoRead, `80b490` RepresentativeColor, `7fbd30` rwD3D9Im2DRenderIndexedPrimitive, `7551f0` rpD3D9VertexDeclarationUnInstV3d, `81ea70` rwD3D9DecompressDXT3, `7cb190` rpD3D9SkinVertexShaderBeginCallBack, `803740` RwRGBAToPixel, `75d9d0` RpGeometryIsCorrectlySorted, `813a10` rpMatFXD3D9AtomicMatFXEnvRender, `7c8d60` rxD3D9SkinInstance, `752320` rpD3D9VertexDeclarationInstWeights, `7fe420` rwD3D9RWSetRenderState, `801c30` rwFreeListAllocReal, `74c800` RpGeometryUnlock, `7c70c0` SkinFindNumUsedBones, `803760` RwRGBASetFromPixel, `752ad0` rpD3D9VertexDeclarationInstV3d, `80bf20` RwPalQuantMatchImage, `7544e0` rpD3D9VertexDeclarationInstV2d, `81e720` rwD3D9DecompressDXT1, `75b500` RpTriStripDefaultCost, `803950` RwImageCopy, `7531b0` rpD3D9VertexDeclarationInstV3dComp, `80aa80` RwPalQuantAddImage, `753b60` rpD3D9VertexDeclarationInstV3dMorph, `80c430` GetIndex

**9044: frame / argument slot + bitfield decrement** (1)

`7c8060` rpD3D9SkinVertexShaderAtomicRender

**9044: frame / argument slot + per-return epilogues / unmerged tails** (16)

`763a80` rpGeometryNativeRead, `80bca0` CalcNodeWeights, `811a90` MatFXAtomicStreamRead, `811b90` MatFXWorldSectorStreamRead, `7c6c30` SkinGeometryWrite, `80a930` RwChunkGroupBeginStreamWrite, `8111f0` MatFXMaterialStreamWrite, `749b70` RpClumpForAllAtomics, `7c6be0` SkinGeometrySize, `804e60` rwTextureChunkInfoRead, `806be0` RxLockedPipeAddFragment, `7cdf60` RtBMPImageRead, `8049f0` RwTexDictionaryStreamWrite, `7c72a0` SkinAtomicRead, `811410` MatFXMaterialStreamRead, `7c6d20` SkinGeometryRead

**9044: frame / argument slot + sunk pushes** (11)

`74bfe0` RpGeometryTransform, `80cd10` RwImageCreateResample, `7cc920` RpUVAnimKeyFrameStreamWrite, `7cb540` rpSkinPrepareAtomicMatrixWorldSpace, `74dcc0` rpMaterialChunkInfoRead, `8043f0` RwRasterRead, `750480` WorldCameraSync, `74bd40` rpClumpChunkInfoRead, `810630` rxSelectionSort, `80ca20` ImageResampleGetSpan, `80c600` RwImageResample

**9044: frame / argument slot + sunk pushes + per-return epilogues / unmerged tails** (4)

`80b5d0` assignindex, `804b70` writeNativeTexture, `749970` RpClumpCreateSpace, `758ec0` rpMeshRead

**9044: per-return epilogues / unmerged tails** (72)

`802280` rwImageOpen, `8046e0` RwTextureStreamRead, `803d00` RwImageStreamWrite, `74fda0` RpWorldPluginAttach, `755980` rpD3D9FindFormatV3d, `7fb480` rwD3D9Im2DRenderOpen, `810bf0` MatFXOpen, `7c51d0` RpHAnimHierarchyUpdateMatrices, `7641c0` rpWorldSectorNativeRead, `811c80` RpMatFXMaterialSetEffects, `806ac0` RxPipelineClone, `7ff070` rwD3D9PixelToRGB, `808b40` rwPluginRegistryWriteDataChunks, `74e4b0` rpMaterialListStreamWrite, `762040` PlaneSectorStreamGetSize, `74fee0` WorldOpen, `7eb5c0` RtQuatConvertFromMatrix, `751e30` RpLightStreamWrite, `74e050` RpMaterialStreamWrite, `8027a0` RwImageAllocatePixels, `8035c0` RwImageReadMaskedImage, `810720` rpMatFXStreamWriteTexture, `750280` WorldObjectOpen, `7cc020` RpUVAnimCreate, `7587d0` rpD3D9UsageFlagPluginAttach, `8103d0` rx_rxRadixExchangeSort, `761d60` rpReadWorldRights, `749120` rpReadAtomicRights, `74d7d0` rpReadMaterialRights, `8045e0` RwTextureStreamWrite, `810aa0` RpMatFXPluginAttach, `762960` RpWorldStreamRead, `75e230` SortVertsByMaterialCB, `7c8840` rpSkinGeometryNativeWrite, `748f70` RpAnisotPluginAttach, `7cd410` RtAnimAnimationStreamWrite, `74ced0` RpGeometryStreamWrite, `763f20` rpWorldSectorNativeWrite, `7637f0` rpGeometryNativeWrite, `749910` RpClumpGetNumLights, `749940` RpClumpGetNumCameras, `74e600` rpMaterialListStreamRead, `808d00` RwCameraStreamWrite, `74fb80` RpWorldForAllClumps, `764d30` rwD3D9VSGetNormalInLocalSpace, `7635b0` rpWorldSectorChunkInfoRead, `763620` rpPlaneSectorChunkInfoRead, `7624a0` WorldSectorStreamWrite, `7ebf40` RtSlerpGetMatrix, `763690` rpWorldChunkInfoRead, `763310` PlaneSectorStreamRead, `7516c0` RwCameraForAllClumpsInFrustum, `8090e0` RwBBoxContainsPoint, `7f25a0` RwMatrixTransform, `7cf490` RtDictStreamWrite, `762440` WorldSectorStreamGetSizeActual, `7c75b0` RpSkinCreate, `762740` PlaneSectorStreamWrite, `749bb0` RpClumpForAllCameras, `749c00` RpClumpForAllLights, `808c10` rwPluginRegistrySkipDataChunks, `751660` RwCameraForAllSectorsInFrustum, `806de0` NodeCreate, `761ea0` RpWorldStreamGetSize, `7f2070` RwMatrixInvert, `764e70` rwD3D9VSGetPointInLocalSpace, `7cd220` RtAnimAnimationStreamRead, `762f30` WorldSectorStreamRead, `7cc3b0` RpMaterialSetUVAnim, `762150` RpWorldStreamWrite, `7cf240` RtDictSchemaStreamReadDict, `74b420` RpClumpStreamRead

**9044: sunk pushes** (33)

`8044e0` RwRasterReadMaskedRaster, `756260` rwD3D9LightDirectionalEnable, `749dc0` RpAtomicDestroy, `7f8160` rwD3D9TestState, `816290` rpMatFXSetupBumpMapTexture, `7c50a0` HAnimFrameLinkToHierarchy, `8050c0` PipelineNodeDestroy, `8055f0` RxPipelineNodeForAllConnectedOutputs, `7f56a0` RwD3D9DestroyVertexBuffer, `7f37c0` RwTextureCreate, `7fac10` RwD3D9DeleteVertexDeclaration, `74a880` ClumpAtomicStreamWrite, `7ff270` rwD3D9ImageGetFromRaster, `7fa4f0` RwD3D9GetTransform, `7ecd00` RwStreamSkip, `814270` ApplyEnvMapTextureMatrix, `7f0050` rwFrameCloneRecurse, `755bf0` rpD3D9LightDestructor, `752060` rpLightChunkInfoRead, `811e00` RpMatFXMaterialSetupBumpMap, `7fc4d0` RwD3D9SetSurfaceProperties, `7519f0` RpLightForAllWorldSectors, `74e9e0` rpD3D9RemoveDynamicGeometry, `74f760` RpWorldCreate, `74b060` ClumpAtomicStreamRead, `809aa0` RxHeapAlloc, `74f210` RpWorldUnlock, `7fee20` rwD3D9RGBToPixel, `74da80` RpMaterialClone, `805a20` NodeClone, `7f3d00` rwTextureClose, `807e50` rwResourcesPurge, `7ff450` D3D9Image32GetFromRaster

**9044: sunk pushes + per-return epilogues / unmerged tails** (22)

`7cb390` rpSkinPrepareAtomicMatrix, `74ce60` GeometryStreamGetSizeActual, `74a5e0` RpClumpStreamGetSize, `7f2f70` RwEngineOpen, `7c8740` rpSkinInitialize, `74f140` rpWorldUnregisterWorld, `8077a0` rwFrameListStreamWrite, `7cbf70` rpUVAnimCustomDataStreamRead, `74ef60` rpWorldSectorForAllLocalLights, `7f8580` RwD3D9EngineSetRefreshRate, `8101f0` rwResHeapRealloc, `806990` RxPipelineLock, `7f36a0` RwTexDictionaryDestroy, `7ca850` rwD3D9SkinPrepareMatrixTransposed, `758d70` rpMeshWrite, `7cc870` RpUVAnimKeyFrameStreamRead, `7c8b50` rpSkinSplitDataStreamWrite, `7f5140` TextureRasterDefaultBuildMipmaps, `807750` rwFrameListStreamGetSize, `8084a0` rwPluginRegistryAddPlugin, `7c78a0` rpD3D9SkinVertexShaderMatrixUpdate, `7c8be0` rpSkinSplitDataStreamRead
