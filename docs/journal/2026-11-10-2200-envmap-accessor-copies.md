# 2026-11-10: CustomEnvMapPipeMaterialData's accessor copies

**Done:** 11 `sub_` copies, accepted with no source change (#221, #224):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 5d5e40 | `?GetfEnvScaleX@CustomEnvMapPipeMaterialData@@QAEMXZ` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5e60 | `?GetfEnvScaleY@CustomEnvMapPipeMaterialData@@QAEMXZ` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5e80 | `?SetfEnvScaleX@CustomEnvMapPipeMaterialData@@QAEXM@Z` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5ea0 | `?SetfEnvScaleY@CustomEnvMapPipeMaterialData@@QAEXM@Z` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5ec0 | `?GetfEnvTransSclX@CustomEnvMapPipeMaterialData@@QAEMXZ` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5ee0 | `?GetfEnvTransSclY@CustomEnvMapPipeMaterialData@@QAEMXZ` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5f00 | `?SetfEnvTransSclX@CustomEnvMapPipeMaterialData@@QAEXM@Z` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5f20 | `?SetfEnvTransSclY@CustomEnvMapPipeMaterialData@@QAEXM@Z` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5f40 | `?GetfShininess@CustomEnvMapPipeMaterialData@@QAEMXZ` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d5f60 | `?SetfShininess@CustomEnvMapPipeMaterialData@@QAEXM@Z` | `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` | `ZN25CCustomBuildingDNPipeline11DestroyPipeEv` (5d5fa0), `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp` |
| 5d8080 | `?IsTextureUsingEnvMap2FX@CCustomCarEnvMapPipeline@@CAHPAURwTexture@@@Z` | `Game/Pipes/MBR/CustomCarEnvMapPipeline.cpp` | `ZN24CCustomCarEnvMapPipeline20CustomPipeInstanceCBEPvP22RxD` (5d8490), `Game/Pipes/MBR/CustomCarEnvMapPipeline.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are: each is in a run of inline copies right before (or among) the functions of the file whose object emits it in our build, which is where each file's copies are in this exe; Android's source of that file calls it; and it's the copy that object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes.
