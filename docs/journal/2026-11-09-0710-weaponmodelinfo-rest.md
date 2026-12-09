# #93: the rest of WeaponModelInfo.cpp's chunk

**Done.** Almamu's #1149 took CWeaponModelInfo::Init and SetClump and left the rest. The rest of the range isn't
CWeaponModelInfo's: `4c9970`-`4cdddf` is RenderWare's D3D9 raster code (the SDK's d3d9raster.c and d3d9texdic.c, plus
the game's own `RwD3D9IndexBufferCreate` and `_rwD3D9ResourceEntryInstanceDataDestroy`), and `4cdde0`-`4ce0b0` is the
start of AnimBlendAssocGroup.cpp. The raster code was built with the game's compiler and flags (statics take arguments
in registers, and the SDK object's bytes don't match), so it went into `src/Game/RwStuff/d3d9raster.c` and
`d3d9texdic.c`, outside `src/RenderWare`, ordered as the game emits it. AnimBlendAssocGroup.cpp started with Android's
bodies; its used inlines (`4cdde0`-`4cde60`) and CAnimBlendStaticAssociation's vector deleting destructor (`4cdf50`)
stay in asm.

**Learned.** See the symptoms of this date: RenderWare built with the game's flags, block-scoped locals sharing slots,
a `const` local copy of a global, and an 8-byte struct aligning the frame. Asm labels renamed: `sub_4c9e80`,
`sub_4cb560`, `sub_4cb5b0`, `sub_4cc0c0`, `sub_4cc5c0` (from `??`-names or wrong guesses), `_rwD3D9RasterRenderQuad`
and `_rwD3D9RasterRenderGeneric` (the SDK's names for `4ca5a0` and `4cad90`, which had them shifted by one),
`_rwD3D9CreateCameraTextureRaster` (`4cb9c0`) and `__rwD3D9FindCorrectRasterFormat` (`4cc1d0`), both by the SDK
object's order and bodies.

**Next.** `_rxD3D9VideoMemoryRasterListRestore` (`4cc970`) and `_rwD3D9NativeTextureRead` (`4cd820`) aren't written.
Of the drafts, `rwD3D9RasterCopyQuad` is the key one: once it keeps the raster out of `ebp`, cl should pass it in
`eax`, which would fix `rwD3D9RasterRenderGeneric` and the three `_rwD3D9RasterRender*` wrappers with it.
