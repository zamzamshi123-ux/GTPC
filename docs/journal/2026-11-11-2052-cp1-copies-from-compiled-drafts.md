# cp1: copies only a draft emits, with that draft compiled in the matching build

## Done

27 still-asm copies match once one draft of the file after their run is compiled in the matching build, as
2026-11-11-1551 did for PedIntelligence.cpp. The same sweep as 2026-11-11-2037, run on the `--nonmatching` build's
objects, tied each to one name; `emitwho` then found the one `#ifdef NONMATCHING` block that makes the object emit it.
That block's guard is gone, with a comment saying why, in 16 drafts: `RequestModelStream` and `RemoveLeastUsedModel`
(streaming.cpp), `CreateRoadBlockBetween2Points`, `CAnimManager::LoadAnimFile`, `CEntity::PreRender`,
`CalcColoursForPoint`, `AdditionalOptionInput`, `CRadar::DrawBlips`, `DrawMissionTimers`, `DrawTriPlants`,
`ComputeRouteRoundEntityBoundingBox`, `CPedScriptedTaskRecord::Process`, `ProcessAnimGroups`, `StoreShadowForPole`,
`RenderSkyPolys` and `ProcessOneOccluder`. Their rows stay `nonmatching` and their asm is still what's linked; the
build matched with all 16 compiled, with no other function changing. `5dac10` and `5dac40` aren't inline: they're the
file's statics, which only `DrawTriPlants` calls.

## Left

- Copies whose draft is a script command handler (script.cpp, script11.cpp, script13.cpp, script9.cpp), or in carai.cpp,
  carctrl.cpp (#27), Camera.cpp, the Audio units, player.cpp, TaskCollisionResponse.cpp, TaskPlayer.cpp and
  PostEffects.cpp: held by others.
- `712f10`-`712f40` (clouds.cpp), `421120` (carctrl.cpp) and TaskCarUtils.cpp's `64e4b0`: the only blocks that could
  emit them don't compile on their own, as they need declarations under `#ifdef NONMATCHING` elsewhere.
