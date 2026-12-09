# 2026-12-04: the renderer's LOD and in-the-sky tests follow a remote-controlled vehicle (GTA_FIXES, from SilentPatch, spA, #5007)

**Done.** SilentPatch's "correct streaming when using RC vehicles" (SilentPatch for GTA SA, MIT, by Silent, used with
his permission; its changelog names Supply Lines), rewritten as plain source under `GTA_FIXES` in
`CRenderer::ConstructRenderList` (Renderer.cpp).

**Cause, in our source.** `ConstructRenderList` sets two things from the player each frame, under a test that the
player is in the main map (`GetAreaCode() == AREA_MAIN_MAP`):

- `ms_lowLodDistScale`, the camera height's scale of the LOD distances (1 up to 80 units, 2.2 from 250), times the
  timecycle's LOD multiplier;
- `ms_bInTheSky`, when the player is 50 units over the ground and 10 over the buildings in a vehicle
  (`FindPlayerVehicle()`), which stops `ScanSectorList`'s requests of the full models, as when flying.

The player is `FindPlayerPed()`: CJ. With a remote-controlled vehicle (`CPlayerInfo::pRemoteVehicle`, from
`CRemote::GivePlayerRemoteControlledCar`/`TakeRemoteControlOfCar`) the camera follows that vehicle, but the tests were
still CJ's: his area (with CJ outside the main map, the scale stayed 1, so the LODs came in at their nearest), his
height, and `FindPlayerVehicle` without the remote vehicle (its `bReturnRemoteVehicle` is false by default).

**The change.** Under `#if defined(GTA_FIXES)`: when the player has a remote-controlled vehicle, the tests take that
vehicle in CJ's place, and the in-the-sky test asks `FindPlayerVehicle(-1, true)`, as SilentPatch does. Without one
nothing changes. (SilentPatch also takes CJ's own vehicle in his place; its area and height are CJ's, so that part is
left out.)

**Checked.** The non-matching build with `--fixes` compiles and links it; the matching build is unchanged.

**Next.** #5007's list.
