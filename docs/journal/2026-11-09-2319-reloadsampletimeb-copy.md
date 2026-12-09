# CWeaponInfo::GetReloadSampleTimeB, Weapon.cpp's copy (#331)

**Done:** `CWeaponInfo::GetReloadSampleTimeB` (73a2b0, labelled `CWeaponInfo__weaponAimRelated`), the inline copy
Weapon.cpp already emits, compares byte for byte and is accepted from there with no new source.

**Left:** `sub_73A2E0` (73a2e0) next to it sets bit 4 of the byte at 0x25 from its argument, but nothing calls it, so it
stays in asm; the rest of #331 as before.
