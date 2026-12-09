# 2026-11-12: Still-asm game functions outside Core/Control/Collision/Maths/ModelInfo (dc3, part 1)

**Done:** 15 functions match.

- InteriorGroup.cpp's header-constant block (84f440-84f4e0, #383): its three header constants (866d18-866d20) are
  followed straight away in `.rdata` by InteriorGroup.cpp's own `-7.0f` (866d24), so the block is InteriorGroup.cpp's
  and not InteriorBedroom's; it now includes handlingMgr.h, as InteriorKitchen.cpp does.
- `CTaskComplexSequence::SetCanBeEmptied` (463610, script.cpp), `CPathNode::GetCoors(CVector &) const` (667310,
  TaskGoTo.cpp), `CVehicle::UsesTandemSeating` (63a010), `CVehicleAnimGroup::UseTruckDriveAnims` and its static
  (639fb0, 639fe0, TaskCar.cpp), `UseKartDriveAnims` and its static (6d09d0, 6d09e0, Vehicle.cpp), each by fixing its
  header body (symptom 0805). TaskCar.cpp's draft `CTaskSimpleCarDrive::ProcessArmBopping` is compiled in the matching
  build for the Truck pair, its row still `nonmatching`.
- `CAEAmbienceTrackManager`'s constructor (4d6c70), which AEAmbienceTrackManager.cpp emits since #1939: rows only.

**Learned:** see the symptom. `SetCanBeEmptied` differs from Android's in its test order (ref count first, then `b ==
true`), which the binary shows and Android's order can't give.

**Decided:** left
- 402370-403d07 (Game/Unknown): hand-written protection stubs (register saves round calls through c9e5xx-c9e7xx).
- `84f9a0`-`84fa40`: after NetworkPC.cpp in both `.bss` and `.rdata`, so netload.cpp or network.cpp, both code-less, and
  Android's network.cpp reaches only specialfx.h; `84e110` (MapStats or ModelIndices, no data of its own);
  `850dd0`-`850e70` (no candidate file); `849150`-`8491f0` (between streaming.cpp's and ColStore.cpp's, in .bss and
  .text order, and none of ColBox/ColLine/ColModel/ColSphere reaches Camera.h in Android; ColAccel's block would be with
  the overlay files', like FileLoader_overlay's at 850200).
- `6e52d0` (`CRenPar::InterpolateAll`, one load scheduled differently): WaterLevel.h is #287's.
- `404a10`: CRect's constructor's bytes, whose own copy is at 5b3160, and IplStore.cpp has no other class those bytes fit.
- Claimed areas (Events.cpp, TaskPlayer, PointLights, Sprite, Heli, CustomBuildingRenderer, TaskJumpFall's run in
  TaskInterior's slots) and std:: copies (PedAttractor's vector functions).

**Next:** the similarity sweep over the rest of the free slots, file by file, looking at the diffs of hits under 0.9.
