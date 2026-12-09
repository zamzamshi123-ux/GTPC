# 2026-11-21: dat12, unread globals from Android and the SDK, and the room between sections (#2746)

**Done:** runs from data-map's "(unknown)" bucket (datU's owner table on #2746) that nothing on PC reads, placed with
their definitions:
- **BulletInfo.cpp:** Android's `char *pTempStrings[7]` (BulletInfo.cpp:28) is the `.data` at 8d60e8, and its six
  strings are the `.rdata` at 872b18-872b4c, last-used first. Its "Head" is the one AnimManager has already
  (85ee9c). The byte at 8d60e7 is lights.cpp's slot's room.
- **Weapon.cpp:** Android's `fReloadAnimSampleFraction[5]` (Weapon.cpp:99) is 8d612c-8d6140, right after
  `PELLET_COL_SCALE_RATIO_MULT`, with Android's values.
- **Bike.cpp:** Android's `fFlySpeedMult` (Bike.cpp:646), `bTestDbg` and `fSteerAng1`-`3` (Bike.cpp:2362) are
  8d3218-8d322c, ahead of `fBikeBurstForceMult`, defined in Android's places (`data-rows.py --grow`).
- **badevice.c:** the SDK object's `.rdata` has `_rwBuildDateTime` after rcsid, the "\nCore built at Sep  4 2003
  06:48:34\n" at 884674 (the SDK made it from `__DATE__` and `__TIME__`).
- **rpuvanim.c's `rpUVAnimModule` and rpmatfx.c's `MatFXInfo`:** set to 0, as the original has them in their files'
  `.bss`, not with the commons. VC6 puts a definition there only when it has an initialiser (#3636's note, dat5's
  lead for `MatFXInfo = {{0,0},NULL}`). rpuvanim's row grows to 12. data-rows.py placed rpmatfx's `.bss` (c9ab50-c9ab8c),
  which compiles the same with its drafts (#3529).
- **d3d92drend.c:** the 4 zeros at 8848a4 are its slot's room, before d3d9rendst.c's 8-aligned `.rdata`.

Every unit's functions still match (try-func.py --all). Eight asm files are gone.

**Left of datU's table for later:** fluff.cpp's 8d5890-8d5b98, which is Android's `ScrollCharSet[295]` followed by
nine PC-only scroll-bar messages with no names. TexturePool.cpp's extra byte (8d6085). RealTimeShadow's 1/130/0.8/1
(8d5208). The debug-menu strings and their three pointer tables, which have no names. The CRT's and D3DX's bytes.

**Gates:** see the pull request. data-coverage.py on a5036d8cd and after: `.rdata` 0x1296 bytes in 58 files to 0x1236 in 55, `.data` 0xb0d in 31 to 0xac8 in 28, `.bss` 0x29f8 in 19 to 0x29b4 in 17.
