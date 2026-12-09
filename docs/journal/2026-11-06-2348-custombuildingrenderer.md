# 2026-11-06: CustomBuildingRenderer.cpp

**Done:** the seven `CCustomBuildingRenderer` functions of #224 match from Android's source: `Initialise`, `Shutdown`,
`PluginAttach`, `AtomicSetup`, `IsCBPCPipelineAttached`, `UpdateDayNightBalanceParam` and `Update`. New minimal headers
`src/Game/Pipes/CustomBuildingRenderer.h`, `src/Game/Pipes/MBR/CustomBuildingPipeline.h` and
`src/Game/Pipes/MBR/CustomBuildingDNPipeline.h` declare what they use, with RW types from the SDK headers.

**Learned:** PC's renderer leaves out Android's prelit flag test and calls `sub_5d6830(0)` in `Update` (see
`docs/symptoms/`). `CClock::GetMinutesSinceMidnight` and the `/ 60.0f` divisions give the `fmul` by 1/60 directly.
Accepting `Update` before `UpdateDayNightBalanceParam` wrote an alias row for the callee, which was deleted as it's compiled
in the same file; the link matched with or without it.

**Decided:** the seven placeholders under #224 are left in asm. `sub_5D8060`..`sub_5D80C0` are unreferenced inline copies
(`sub_5D8090` compares three dwords with `CCustomCarEnvMapPipeline::fakeEnvMapPipeMatData`), and `sub_5D80D0` is an
unreferenced D3D9 instance routine (`RwD3D9CreateVertexBuffer`, `_rpD3D9VertexDeclarationInstV3d`); all sit right before
`CCustomCarEnvMapPipeline::CustomPipeInstanceCB`, so they belong to CustomCarEnvMapPipeline.cpp. This file's own inline
copies are `sub_5D7E80`..`sub_5D7EB0` (two `m_fDNBalanceParam` setters, then `mov eax, ecx` and `ret`), filed under
CustomBuildingPipeline.cpp's chunk and left alone.

**Next:** nothing left in this file.
