# 2026-11-13: ch4, CPedIntelligence::GetMaxNumVehiclesInRange (5f1360)

**Done:** 5f1360 (`mov eax, 10h` / `ret`) matches as `CPedIntelligence::GetMaxNumVehiclesInRange`, an inline returning
`CEntityScanner::MAX_NUM_ENTITIES`, with `CPedGeometryAnalyser::ComputeClearTarget` reading its loop count from it.

**Learned:** the evidence is where it sits and what Android declares
(docs/symptoms/2026-11-13-0426-an-unnamed-stub-*): the copy comes right after `GetNearbyVehicles`'s (5f1350) in
PedGeometryAnalyser.cpp's run, Android's PedIntelligence.h declares `int GetMaxNumVehiclesInRange() const;` on the line
after `GetNearbyVehicles` with no body (nothing there calls it out of line), `GetMaxNumPedsInRange` beside
`GetNearbyPeds` has the same body, and `ComputeClearTarget` has `const int N = 16;` right after its
`GetNearbyVehicles()`. asm2 had ruled out `GetMaxNumPedsInRange` for it, whose copy is at 4893f0. TaskBasic.cpp and
TaskGoTo.cpp have the same `GetNearbyVehicles()` / `const int N = 16;` pairs and link after this file, so they'd share
this copy if they call it too: not changed, as nothing shows it either way.

The inline's line in PedIntelligence.h flips `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180, 9
bytes at 5f8467 to 5f8470, #1602's pad in PedGroup.cpp) and nothing else. With #2124's Ped.h declaration in as well,
`CCam::Process_DW_HeliChaseCam` (51a740) flips 4 bytes too; either alone leaves it.

**Decided:** the pad is left for the maintainer.

**Next:** unit correction for config/functions.csv: 5f1360 from Game/Peds/PedFight.cpp to
Game/Peds/PedGeometryAnalyser.cpp.
