# 2026-12-04: the Quadbike's wind and handlebars (GTA_FIXES, from SilentPatch, spH, #5007)

**Done.** SilentPatch's two Quadbike animation fixes (SilentPatch for GTA SA, MIT, by Silent, both contributed by
Wesser, used with his permission): the wind on the player's clothes, and the handlebars following the rider's
steering, rewritten as plain source under `GTA_FIXES` in `CPed::PreRenderAfterTest` and `CBike::ProcessRiderAnims`.

**Cause, in our source.**
- `CPed::PreRenderAfterTest` flaps the player's clothes in the wind (scaling the neck and other bones by the forward
  speed) when driving a bike or a car that `IsOpenTopCar`. The Quadbike is a car (`CQuadBike` is a `CAutomobile`)
  that isn't an open-top car, so riding one, nothing moved.
- `CBike::ProcessRiderAnims` (bikes, BMXs and the Quadbike) eases `m_fAnimLeanLeft` towards the steering lean. While
  the rider walks the bike back, does a drive-by or nearly stands (under `PED_BIKE_FOOTDOWN_SPEED`), those animations
  blend the steering ones out, so the rider's hands don't steer, but the lean still eased to the full steer. The
  Quadbike's handlebars (`CQuadBike::PreRender`) turn by `m_fAnimLeanLeft`, so at a standstill they turned on their own.

**The change.** Under `#if defined(GTA_FIXES)`, as SilentPatch's patches do: the wind test counts the Quadbike
(`VEHICLE_TYPE_QUADBIKE`) with open-top cars, and the steering lean is 0 with the walk-back or a drive-by animation on,
or under the foot-down speed. Like SilentPatch's, the second is for every rider of `ProcessRiderAnims`; on a bike or a
BMX the steering animations are blended out then, so only the Quadbike's handlebars show it.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
