# 2026-11-13: free2, the free pool's even ranks: three matches (one FAKEMATCH), seven drafts read

Task: the FREE pool (nonmatching drafts on origin/main ea1906862 with no comment naming their address on their chunk
issue in the previous six hours, Camera.cpp left out), ranked by `helpers/s24/sd.py`'s sequence diff. 47 drafts were
free out of 188; free1 took the odd ranks and wrote the ranking to `nearmiss/free-pool.txt`, this pass the even ones.

**Matched**
- `FireOneInstantHitRound` (73af00, #39): the ped's position and the bullet path are one variable, Android's unused
  `Temp`, declared in the hit block; the path is set with `FromSubtract` (an assignment from `operator-` copies through
  a temporary) and vec2DPedDist's members are set x first. The store-before-load order of the position copy is cl's
  alias edge for a local whose address escapes (Normalise takes it); symptom 1717-a-store-ahead-*.
- `CAEVehicleAudioEntity::ProcessAIHeli` (4fee20, #137): FAKEMATCH #2302, six redundant bracket pairs ahead of the
  capped region's end (any six or seven match) and one in the Apache arm.
- `CTaskComplexGotoDoorAndOpen::CreateFirstSubTask` (66bd40, #52): the three door offsets in .data made `static`, with
  Android's `m_target1 = ...; m_target2 = ...;`. A non-static global may be aliased, so cl kept m_target1's stores
  ahead of the next target's loads; symptom 1717-a-static-global-*.

**Read, unchanged in code** (comments extended where something new was measured)
- `ReadStreamedScriptData` (470750): the three jumps' NewVar ranges tie at prio 32 and each prefers its predecessor's
  eax; the original rotates eax/ecx/esi/edx.
- `GetMovieMedia` (4e7990): a constant result set only on the missing-track path is propagated (`mov ax`) whatever its type.
- `CPlane::PreRender` (6c94a0): the hydraulics compare's two loads tie in the scheduler, limit first in the block; the
  same compare in ProcessControl emits the member first.
- `RpGeometryCreate` (74ca90): numVerts' later range takes edx at prio -14; Android's `||` test gives the same registers.
- `AddToListOfConnectedLodObjects` (470980), `AddWaterLevelTriangle` (6e7d40: all 36 per-arm assignment orders of
  the last branch), `CreateRoadBlockBetween2Points` (4619c0), `_rwFreeListAllocReal` (801c30), `FillBuffer` (5027d0):
  no new lead in the time given.

**Tools** (worktree build/lg): `lc.sh`/`lc6.sh` (logging compile of a unit with the build's flags), `var.py` (a
variant copy through the logging compiler), `tv.py` (variants applied in place, try-func plus sequence diff, file
restored), `stsweep.py` (the static-global lever over every draft of seven units).
