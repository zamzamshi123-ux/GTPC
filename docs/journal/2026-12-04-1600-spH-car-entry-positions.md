# 2026-12-04: no jump at a van's rear doors, and CJ doesn't sink into a bike jumped on from the front (GTA_FIXES, from SilentPatch, spH, #5007)

**Done.** SilentPatch's two car entry position fixes (SilentPatch for GTA SA, MIT, by Silent, both contributed by
B1ack_Wh1te, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CCarEnterExit::GetPositionToOpenCarDoor` and `CTaskUtilityLineUpPedWithCar::GetLocalPositionToOpenCarDoor`
(TaskCarUtils.cpp).

**Cause, in our source.**
- `CCarEnterExit::GetPositionToOpenCarDoor`, the point a ped walks to before getting in, leaves out the seat offset
  (`fSeatOffsetDist`) for a van's rear doors when `pHandling->AnimGroup == 101`. The handling's animation group counts
  from `ANIM_VEH_STD` (88): the van's is 13, and 101 is `ANIM_VEH_VAN`'s own number, which no group is. So the walk
  ended at the offset point, while `GetLocalPositionToOpenCarDoor`, which keeps the ped lined up as the animation plays,
  leaves the offset out for vans (`bIsVan`): the ped jumped sideways as the rear door animation started.
- For a bike's front (`CAR_WINDSCREEN`), `GetPositionToOpenCarDoor` negates the animation offset's z before adding it
  to the seat's position, but `GetLocalPositionToOpenCarDoor` adds it as it is, so during the animation CJ was pulled
  the offset's height twice over the other way, into the bike.

**The change.** Under `#if defined(GTA_FIXES)`, as SilentPatch's two byte patches do: the van test is
`AnimGroup + ANIM_VEH_STD == ANIM_VEH_VAN` (its 13), and the front line-up's height is the seat's less the offset's.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
