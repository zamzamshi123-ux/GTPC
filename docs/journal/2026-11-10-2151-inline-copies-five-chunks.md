# 2026-11-10: inline copies across five chunks

**Done:** 12 `sub_` copies, accepted with no source change (#307, #244, #219, #154, #3):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 71d910 | `?SetHeight@COccluder@@QAEXM@Z` | `Game/Renderer/occlusion.cpp` | `Z15CalcScreenCoorsRK7CVectorPS_PfS3` (71da00), `Game/Renderer/occlusion.cpp` |
| 71d990 | `?SetRotX@COccluder@@QAEXM@Z` | `Game/Renderer/occlusion.cpp` | `Z15CalcScreenCoorsRK7CVectorPS_PfS3` (71da00), `Game/Renderer/occlusion.cpp` |
| 71d9b0 | `?SetRotY@COccluder@@QAEXM@Z` | `Game/Renderer/occlusion.cpp` | `Z15CalcScreenCoorsRK7CVectorPS_PfS3` (71da00), `Game/Renderer/occlusion.cpp` |
| 71d9d0 | `?SetRotZ@COccluder@@QAEXM@Z` | `Game/Renderer/occlusion.cpp` | `Z15CalcScreenCoorsRK7CVectorPS_PfS3` (71da00), `Game/Renderer/occlusion.cpp` |
| 610d50 | `?SetAimImmediate@CTaskComplexKillPedOnFoot@@QAEX_N@Z` | `Game/Peds/Population.cpp` | `ZN11CPopulation10InitialiseEv` (610e10), `Game/Peds/Population.cpp` |
| 610d70 | `?SetWaitForPlayerToBeSafe@CTaskComplexKillPedOnFoot@@QAEX_N@Z` | `Game/Peds/Population.cpp` | `ZN11CPopulation10InitialiseEv` (610e10), `Game/Peds/Population.cpp` |
| 5d2430 | `?Construct@CPlayerPedDataSaveStructure@@QAEXPAVCPlayerPedData@@@Z` | `Game/SaveLoad/savegame_overlay.cpp` | `ZN24CPlayerInfoSaveStructure9ConstructEP11CPlayerInfo` (5d24b0), `Game/SaveLoad/savegame_overlay.cpp` |
| 5d2470 | `?Extract@CPlayerPedDataSaveStructure@@QAEXPAVCPlayerPedData@@@Z` | `Game/SaveLoad/savegame_overlay.cpp` | `ZN24CPlayerInfoSaveStructure9ConstructEP11CPlayerInfo` (5d24b0), `Game/SaveLoad/savegame_overlay.cpp` |
| 538af0 | `?ConvertTo2D@CVector2D@@SA?AV1@ABVCVector@@@Z` | `Game/Core/Fire.cpp` | `ZN5CFire10InitialiseEv` (538b30), `Game/Core/Fire.cpp` |
| 538b10 | `?GetPosnOnVehicle@CVehicleModelInfo@@QAEABVCVector@@W4VehiclePartPosn@@@Z` | `Game/Core/Fire.cpp` | `ZN5CFire10InitialiseEv` (538b30), `Game/Core/Fire.cpp` |
| 537a80 | `?GetFirstModel@CColStore@@SAHH@Z` | `Game/Core/FileLoader.cpp` | `ZN11CFileLoader22LoadCollisionModelVer4EPhjR9CColModelPKc` (537ae0), `Game/Core/FileLoader.cpp` |
| 537ab0 | `?GetLastModel@CColStore@@SAHH@Z` | `Game/Core/FileLoader.cpp` | `ZN11CFileLoader22LoadCollisionModelVer4EPhjR9CColModelPKc` (537ae0), `Game/Core/FileLoader.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are: each is in a run of inline copies right before (or among) the functions of the file whose object emits it in our build, which is where each file's copies are in this exe; Android's source of that file calls it; and it's the copy that object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes.
