# 2026-12-04: the weapon cheats' melee weapons get a round, so a pickup doesn't swap them (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed a bug causing cheat-spawned melee weapons to be forcibly replaced by other melee weapons
upon walking into a pickup" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain
source under `GTA_FIXES` in cheat.cpp.

**Cause, in our source.** `CCheat::WeaponCheat1` gives the brass knuckles and the bat 1 round, but `WeaponCheat2`
gives the knife 0 and `WeaponCheat3` the chainsaw 0 (both players), the katana cheat (`NinjaCheat`) the katana 0 and
the parachute cheat the parachute 0. `CPickup::Update` takes a weapon slot as empty when its weapon isn't unarmed but
has no ammo (and the slot's group doesn't share ammo): walking into another weapon of the same slot then gives it
without the "press to swap" prompt, and the cheat's weapon is gone.

**The change.** Under `#if defined(GTA_FIXES)`: those six `GiveWeapon` calls give 1 round (`CHEAT_MELEE_AMMO`, 0 in
the `#else`), as SilentPatch patches them.

**Checked** headless under wine, with `scene-hook.patch` and a scratch probe (not committed) in the
`build.py --nonmatching` exe, with and without `--fixes`: once the scene is ready the probe runs `WeaponCheat2` and
reads the knife's slot. PC: weapon 4 (the knife), 0 rounds; `--fixes`: the knife, 1 round. The pickup itself wasn't
walked into; its test is read from `CPickup::Update`.

**Next.** #5007's list.
