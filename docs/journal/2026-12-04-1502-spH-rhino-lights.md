# 2026-12-04: the Rhino has lights (GTA_FIXES, from SilentPatch, spH, #5007)

**Done.** SilentPatch's Rhino lights fix (SilentPatch for GTA SA, MIT, by Silent, contributed by rx, used with his
permission), rewritten as plain source under `GTA_FIXES` in `CAutomobile::PreRender` and `CAutomobile::Render`.

**Cause, in our source.** `CAutomobile::PreRender` calls `DoVehicleLights` (the lights, coronas and shadows), and
`CAutomobile::Render` `DoHeadLightBeam`, only when the model isn't the RC Bandit, -2 or `MODEL_RHINO` (and the car
isn't an RC vehicle or a heli). SilentPatch calls the Rhino test a III and Vice City leftover. SA's Rhino model has its
`headlights` and `taillights` frames (read from the install's `gta3.img`, in place, nothing copied), so PC's Rhino
never showed any light.

**The change.** Under `#if defined(GTA_FIXES)`: both tests leave the Rhino out, as SilentPatch's patch of the two
`MODEL_RHINO` compares does. The RC Bandit, -2, RC vehicles and helis are tested as before.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
