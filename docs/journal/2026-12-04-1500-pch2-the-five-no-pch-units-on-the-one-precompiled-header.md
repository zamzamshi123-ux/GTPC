# 2026-12-04: the five no-PCH units on the one precompiled header (#4885, pch2)

**Done:** AnimBlendAssocGroup, AnimBlendAssociation, cutscenecamera, CarFXRenderer and PC_PlantsMgr_overlay compile with
precompiled.h. No unit has `PrecompiledHeader` `NotUsing` any more, so the no-PCH exception (#3750, 2026-11-25) is empty
and its comment in ide/vs2025/gtasa.vcxproj goes. Each unit reads headers only for their IL, tagged FAKEMATCH #4966
under the user's 2026-12-04 ruling ("anything tagged"):

| unit | pad(s), where | the window it hits |
|-|-|-|
| PC_PlantsMgr_overlay | cover.h ahead of setGeometryPreLitLum | setGeometryPreLitLum and loadGrassModelSet above `CRGBA::~CRGBA` (`.pch` 0x55e0) |
| cutscenecamera | setpieces.h ahead of FindSplinePathPositionVector | that function above `CVector::operator+=` (0x43c6) |
| CarFXRenderer | fxManager.h after the includes | GetDirtMaterial's record below SetEnvMapLightingMult (0x949a), the unit's functions above GetEnvMapLightingMult (0x94fa) |
| AnimBlendAssociation | PedIntelligence.h and replay.h between AnimBlendNode.h and AnimBlendAssociation.h | AnimBlendNode.h's records below the CAnimBlendSequence accessors, AnimBlendAssociation.h's above `IsRunningCompressed` (0x7d80) |
| AnimBlendAssocGroup | Pad.h, TaskCollisionResponse.h and autopilot.h first | CAnimBlendStaticAssociation's records between `GetHashKey` (0x7855) and `CAnimManager::GetAnimation` (0x80d0) |

**Learned:**
- pch1's "PC_PlantsMgr_overlay is in order but its bytes change" was two static functions held to the end
  (setGeometryPreLitLum, loadGrassModelSet): order.py checked externals only. With statics it shows them.
- A pad goes where the window is, not on the first line: between two include lines (AnimBlendAssociation) or ahead of
  one function (cutscenecamera, PC_PlantsMgr_overlay). AnimBlendAssocGroup's window is 0x4f0 bytes wide and no single
  header hit it; three did. Headers that include the animation headers themselves don't work as pads there (the records
  move with them).
- cutscenecamera's full build matches with the pad ahead of FindSplinePathPositionVector; pch1's first-line pad changed
  DeleteCutSceneCamDataMemory's bytes.

**Gates** (on origin/main 12ecf0baf): in the PR.
