# 2026-12-04: the firela's ladder can be raised (GTA_FIXES, from SilentPatch, spH, #5007)

**Done.** SilentPatch's firela ladder fix (SilentPatch for GTA SA, MIT, by Silent, used with his permission),
rewritten as plain source under `GTA_FIXES` in `CAutomobile::ProcessControl` and `CCam::Process_FollowCar_SA`.

**Cause, in our source.** The ladder is all there but one call. `CAutomobile::UpdateMovingCollision` handles
`MODEL_FIRELA` with the cement truck: it moves `m_nSuspensionHydraulics` by the right stick's up/down
(`GetCarGunUpDown`; SilentPatch: the stick down or Num2 raises it), or by a script's value. `CAutomobile::PreRender` turns the firela's
swinging `CAR_MISC_B` (the ladder; the constructor sets its `ChassisDoor` swinging) by it. But `ProcessControl` calls
`UpdateMovingCollision` only for the Packer, Dozer, Dumper, Cement truck, Andromada and Forklift, so the player's
firela never moved its ladder. The camera's `Process_FollowCar_SA` also lets the stick's up/down move the camera for
the firela, where it doesn't for those vehicles.

**The change.** Under `#if defined(GTA_FIXES)`, as SilentPatch's two jumps do: `ProcessControl` calls
`UpdateMovingCollision(-1.0f)` for the firela, after the tow truck's case and before the hydraulics', and the follow
camera zeroes the stick's up/down (`StickAlphaOffset`) for the firela as for the other vehicles with moving parts.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
