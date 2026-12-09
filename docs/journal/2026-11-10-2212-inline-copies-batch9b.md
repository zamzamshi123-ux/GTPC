# 2026-11-10: inline copies next to their classes' other copies

**Done:** 10 `sub_` copies, accepted with no source change (#4, #16, #150, #151, #38, #181, #23):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 5334e0 | `??0CSimpleTransform@@QAE@XZ` | `Game/Core/Entity.cpp` | `transformFromObjectSpace_CPlaceable__QAEPAVRwV3D__PAV2_PAV2` (5334f0), `Game/Core/Entity.cpp` |
| 54f050 | `??0CMatrix@@QAE@M@Z` | `Game/Core/Placeable.cpp` | `ZN11CMatrixLinkC2Ev` (54f0c0), `Game/Core/Placeable.cpp` |
| 532970 | `?Remove@CPtrNodeSingleLink@@QAEXAAVCPtrListSingleLink@@PAV1@@Z` | `Game/Core/Entity.cpp` | `CPtrNodeDouble__addToList` (5329a0), `Game/Core/Dummy.cpp` |
| 536f10 | `?SetIsUnimportantStream@CEntity@@QAEX_N@Z` | `Game/Core/FileLoader.cpp` | `ZN11CFileLoader8LoadLineEi` (536f80), `Game/Core/FileLoader_overlay.cpp` |
| 542020 | `?SetWasPostponed@CEntity@@QAEX_N@Z` | `Game/Objects/CutsceneObject.cpp` | `ZN9CPhysicalC2Ev` (542260), `Game/Core/Physical.cpp` |
| 744dd0 | `?ClearJoyInfo@CJoySticks@@QAEXH@Z` | `Game/win/osw.cpp` | `InitUserDirectories` (744fb0), `Game/Core/Pad.cpp` |
| 57c330 | `?GetReturnJustUp@CPad@@QAEEXZ` | `Game/FrontEnd/Frontend_PC.cpp` | `CPad__WheelUpJustDown` (57c400), `Game/Core/Pad.cpp` |
| 57c3a0 | `?ButtonCrossJustUp@CPad@@QAE_NXZ` | `Game/FrontEnd/Frontend_PC.cpp` | `CPad__WheelUpJustDown` (57c400), `Game/Core/Pad.cpp` |
| 57c3c0 | `?GetLeftMouseButtonJustUp@CPad@@QAEEXZ` | `Game/FrontEnd/Frontend_PC.cpp` | `CPad__WheelUpJustDown` (57c400), `Game/Core/Pad.cpp` |
| 5e9540 | `??0CPedTaskPair@@QAE@PAVCPed@@PAVCTask@@H@Z` | `Game/Peds/PedAttractor.cpp` | `ZNK20CPedShelterAttractor15IsAtHeadOfQueueEP4CPed` (5e9680), `Game/Peds/PedAttractor.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are. Each sits in a run of inline copies next to matched copies of the same class or from the same file: 5334e0 among Entity.cpp's copies (`CEntity::GetRandom2dEffect` at 533410, `CPlaceable::TransformIntoWorldSpace` at 5334f0); 54f050 next to Placeable.cpp's `CSimpleTransform(const CMatrix &)` (54f090); 532970 next to `CPtrNodeDoubleLink::Remove` (5329c0, from Entity.cpp); 536f10 in the run with `CColTriangle::Set` (536f50, from FileLoader.cpp), before `CFileLoader::LoadLine`; 542020 among Physical.cpp's `CEntity` flag setters (541ff0 `SetIsInSafePosition`, 542040 `CPhysical::SetHasHitWall`), before `CPhysical::CPhysical`; 744dd0 right before osw.cpp's 744df0; 57c330, 57c3a0 and 57c3c0 among Frontend_PC.cpp's `CPad` copies (57c400 `GetMouseWheelForwardJustDown`), right after Frontend.cpp's last function; 5e9540 next to `CPedTaskPair::Flush` (5e95b0) and `CPedAttractor::ComputeAttractTime` (5e95e0), before PedAttractor.cpp's functions. Each is byte for byte, relocations masked, the copy the listed file's object emits under that name, with no other compiled function giving the same bytes.
