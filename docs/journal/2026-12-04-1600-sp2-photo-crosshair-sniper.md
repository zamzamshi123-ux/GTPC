# 2026-12-04: a gang member's photo shows the camera's frame with the sniper rifle out (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed crosshair issues when the sniper rifle is equipped and a photo is taken by a gang
member" (SilentPatch for GTA SA, MIT, by Silent, used with his permission; that fix by Wesser), rewritten as plain
source under `GTA_FIXES` in `CHud::DrawCrossHairs` (hud.cpp).

**Cause, in our source.** The script's camera effect (`SET_PHOTO_CAMERA_EFFECT`, `CTheScripts::bDrawCrossHair =
SCRIPT_CROSSHAIR_CAMERA`, used when a gang member takes a photo) makes `DrawCrossHairs` draw the camera's frame: its
sizes are the camera's when the player holds the camera or that effect is on. The texture, though, comes from
`CWeaponInfo::GetWeaponInfo(pPlayerPed->GetWeapon()->GetWeaponType(), ...)`'s model's dictionary: the weapon in the
player's hand. With the sniper rifle out, the camera's frame got the sniper scope's texture (the original's call at
58e842, which SilentPatch redirects).

**The change.** Under `#if defined(GTA_FIXES)`: with the script's camera effect on, the weapon info is
`WEAPONTYPE_CAMERA`'s, as SilentPatch has it; otherwise the player's weapon's, as before.

**Checked** by reading only: the branch and the original's call. It wasn't drawn (the effect is a mission's).

**Next.** #5007's list.
