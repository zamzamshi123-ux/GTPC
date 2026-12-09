# 2026-11-07: CCarFXRenderer from source

**Done**: #221's 15 CarFXRenderer functions, `DoRWRenderHorizon` and Android's static `customCarPipelineSetupAtomicCB`
(`dummy_5D5B30`, the callback `CustomCarPipeClumpSetup` passes), with Android's source. `CVehicleModelInfo::GetDirtMaterial`,
`CCustomCarEnvMapPipeline::SetEnvMapLightingMult` and `GetEnvMapLightingMult` (`5d5a90`..`5d5ab0`, filed under
`savegame_overlay.cpp`, #219) came out of the same compile as this file's used inlines, in that order, and were accepted here.

**Learned**: PC's `RemapDirt` walks 16 dirt materials at 0x230 in `CVehicleModelInfo`, where Android has 64.
`InitialiseDirtTexture` needs a dead statement on the alpha byte (FAKEMATCH #614). `DoRWRenderHorizon` sits where Android's
`CCarFXRenderer::PreRenderUpdate` is, and is a tail call to `CClouds::RenderHorizon`.

**Next**: `sub_5D5DF0`..`sub_5D5F90` (16 functions) are left in asm. Nothing refers to them, and most fit the inlines of
Android's `CustomCarEnvMapPipeline.h` (`CompressTranslationFloat8`, `DecompressTranslationFloat8`,
`CustomEnvMapPipeMaterialData`'s compressed-float and shininess getters and setters), with a get and set of a word at 0x10, a
`mov eax, ecx` and a bare `ret`. Coming after this file's functions and before `CustomBuildingDNPipeline.cpp`, which includes
that header, they're likely that file's used inlines (or another pipeline's), and would come out of decompiling it.
