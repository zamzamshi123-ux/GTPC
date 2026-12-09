# 2026-12-04: a clip's last bullet has a muzzle flash (GTA_FIXES, from SilentPatch, spF, #5007)

**Done.** SilentPatch's "a muzzle flash will now show up when firing the last bullet from the clip" (SilentPatch for GTA
SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CTaskSimpleUseGun::FireGun` (TaskAttack.cpp).

**Cause, in our source.** `FireGun` calls `CWeapon::Fire`, drops its result, and then calls `DoGunFlash` only if the
weapon's state is `WEAPONSTATE_FIRING`. `Fire` sets `WEAPONSTATE_FIRING` for each shot, but when the shot empties the
clip (and there is ammo left to reload) it sets `WEAPONSTATE_RELOADING` and returns true, so the clip's last shot had no
flash. SilentPatch replaces the state test (`61ECDC`, the 1.0 US exe's) with a test of `Fire`'s result, still in `al`.

**The change.** Under `#if defined(GTA_FIXES)` `FireGun` keeps `Fire`'s result and shows the flash when it is true; the
original state test is in the `#else`.

**Next.** #5007's list.
