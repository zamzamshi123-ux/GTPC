# 2026-12-04: CJ's shooting lines on mouse and keyboard (GTA_FIXES, from SilentPatch, spG, #5007)

**Done.** SilentPatch's "CJ's shooting dialogue lines now play also when using the keyboard and mouse, not only when
using the gamepad auto-aim" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain
source under `GTA_FIXES` in `CWeapon::Fire` (Weapon.cpp).

**Cause, in our source.** After a shot, `CWeapon::Fire` has the player say `CONTEXT_GLOBAL_SHOOT` only when
`pTargetEnt` is a ped. Only the gamepad's lock-on gives `Fire` a target entity; aiming with the mouse is free aim, so
`pTargetEnt` is `NULL` and CJ never said his shooting lines on mouse and keyboard. The ped under the mouse crosshair is
known: `CPlayerPed::Compute3rdPersonMouseTarget` keeps it in `m_pMouseLockOnRecruitPed`. SilentPatch rewrites the test
at `7427EF` (1.0 US) to save `pTargetEnt` and wraps the `Say` at `74281A` to fall back to that ped.

**The change.** Under `#if defined(GTA_FIXES)`: the ped shot at is `pTargetEnt`, or, when that's `NULL`, the player's
`m_pMouseLockOnRecruitPed`, and the `SHOOT` line plays when that is a ped (the silenced pistol still says nothing). The
original test is in the `#else`.

**Next.** #5007's list: the passengers' comments on running peds over.
