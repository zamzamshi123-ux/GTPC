# 2026-11-07: CCustomCarEnvMapPipeline from source, with thirteen drafts

**Done.** 52 of `Game/Pipes/MBR/CustomCarEnvMapPipeline.cpp`'s 71 functions (#225) match, among them the three pools'
`GetIsFree`, `GetReference`, `SetIsFree`, `SetReference` and `Flush`, `RegisterPlugin`, `CreatePipe`, `DestroyPipe`, the env map
and spec getters and the plugin callbacks. Drafts, each saying what differs: `D3D9GetTransScaleVector`, which does match but cl
only emits it for its draft caller, `sub_5d8590`, `sub_5da790`, `CustomPipeRenderCB`, `SetFxEnvTexture`, `SetFxEnvScale`,
`SetFxEnvTransScl`, `SetFxEnvShininess`, `pluginEnvMatCopyConstructorCB`, `pluginEnvAtmCopyConstructorCB`, `pluginEnvMatStreamReadCB`,
`pluginEnvMatStreamWriteCB` and `pluginSpecMatStreamReadCB`.

**Left in asm.** `sub_5DAAE0` and `sub_5DAAF0` (a setter and getter of a member at 0xB84, no class known), `sub_5DAB80`, `nullsub_358`
and `calculatePlanLocation`, which is `CGrassRenderer::GenPointInTriangle`: it belongs with `PC_GrassRenderer.cpp`, #227. The thirteen
pool functions at 5d9110 to 5d9510 that `functions.csv` files under `OctTree.cpp` belong to this file too, and weren't taken.

**Learned.** PC's render callback does three passes in D3D9: an environment map, a second one through `sub_5d8590`, which slides
along as the vehicle moves, and specular through a zeroed light at slot 1. Eight paint-job colours draw black when lit.
`CustomPipeInstanceCB` is the reinstance callback. The spec pool's name is `CustomSpecMapPipeMaterialDataPool`, where Android's
is shorter. `pluginEnvMatStreamWriteCB`'s form, with both branches around one call, was never reached. See the symptom files of this time.

**Decided.** This file declares its one `CVisibilityPlugins` member itself, so that it doesn't conflict with #324's header.
