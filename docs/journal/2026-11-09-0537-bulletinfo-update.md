# 2026-11-09: CBulletInfo::Update

**Done:** `CBulletInfo::Update` (`7360d0`, #327) matched with Android's source as it is, once the file had Android's
includes and its two globals, `PlayerSniperBulletStart` and `PlayerSniperBulletEnd`, defined. No header changes, no
FAKEMATCHes.

**Decided:** `sub_736830` (`mov eax, ecx; ret`) has no references, so it stays in asm, and #327 stays open for it.

**Next:** more chunks.
