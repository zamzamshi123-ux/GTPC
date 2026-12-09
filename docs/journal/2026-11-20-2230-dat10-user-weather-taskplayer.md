# 2026-11-20: dat10, user.cpp's, Fire.cpp's and FileMgr.cpp's `.bss`, weather.cpp's last 4 bytes, TaskPlayer.cpp's statics (#2746)

**user.cpp** (ba1788-ba1900, 0x178 bytes): Android's three definitions (`CUserDisplay::PlaceName`, `OnscnTimer`,
`CurrentVehicle`) give the original's section. dat9 found that the original's `.CRT$XCU` for the file (8a4bb8) has only
the six header constants' initialisers, though CPlaceName and CCurrentVehicle have out-of-line constructors (571f10,
572030, which nothing calls). Compiled, Android's definitions add no initialiser all the same: the object's
`.CRT$XCU` is still the six. The two constructors, which the file defines and which only store zeros, leave no
dynamic initialiser, and the objects are plain zeros in `.bss`. Every function of the file keeps its bytes. `data-rows.py --grow` moved the row to `OnscnTimer` (ba1788); the section also
grew at its end by PlaceName and CurrentVehicle, which the row now covers by hand (to ba1900, zones.cpp's), with the
asm's three labels there in config/labels. Both asm files are gone.

**weather.cpp** (8d5ff4, 4 bytes): it isn't a variable. CWeather::Update's `fmuls 0x8d5ff4(,%eax,4)` (72c5fb) is
`DyingDown[VarIndex]` with the index incremented first, so nothing reads 8d5ff4. It's the room before DyingDown, a
64-byte function static and so 8-aligned, after AddRain's `rainAlphaMult` (8d5ff0). That row now takes it as fill
(4 to 8 bytes), and asm/data/008d5ff4_unk_8d5ff4.asm is gone.

**TaskPlayer.cpp** (8d2fe8 and 8d2ff0-8d2ff8, 0xc bytes): `FORCE_CROUCH_RELOAD_ANIMS`, `fStandUpBlendDelta` and
`SWIM_AI_PED_MOVESPEED_MULT` were found with the original's bytes on current main, and `data-rows.py data` placed them.

**Fire.cpp and FileMgr.cpp** (b71b60-b71f68, 0x408 bytes, one asm file):
- `CCreepingFire::m_aFireStatus` (b71b68, 32 by 32 bytes) was declared in Fire.h and defined only in asm. It's
  defined at Android's place, ahead of SetReadyToBurn. The file's only other plain global, so its section now starts
  with it, ahead of the header constants, as the original's does: `data-rows.py --grow` moved the row.
- b71b60 and b71b64 are FileMgr.cpp's `CFileMgr::ms_dualLayer` and `ms_layerStart` (CStreaming reads them through
  FileMgr.h's IsDVDDualLayer and GetDVDLayer1Start), after the two directory names. With the precompiled header that
  means they're defined ahead of the names, where Android has them after (its FileMgr.cpp:15-16). The row grew at its
  end by hand (256 to 264 bytes), with the asm's two labels in config/labels.

**Gates:** see the pull request. data-coverage.py on 4ad64a7f7 (with #3631) and after: `.bss` 0x73f8 bytes in 31 files
to 0x6e90 in 28; `.data` 0x11f7 in 35 to 0x11e7 in 33; `.rdata` unchanged.
