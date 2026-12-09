# 2026-11-20: datall, the `.bss` of seven files from data-map.py's list (#2746)

**Done:** seven files' `.bss` sections are placed by `data-rows.py bss`, nine asm files are gone, and two smaller ones
are split off. Each fix was found with bss-order.py, and then each file's own section is the original's, symbol for
symbol. The precompiled header lays out the last plain global defined first, and the dynamically initialised ones
after them, in the order their records were made (docs/decompiling.md's `.bss` order section).
- **zonecull.cpp** (c815c0-c87ae8): Android's two bools are now defined first, so they come after the counts, where
  the original has them (c87acc, c87acd). bRenderCullzones is the unreferenced byte at c87acc.
- **text.cpp** (c1aeb8-c1bdd0): Android's `gGxtString` and `gGxtString2` are defined, in Android's order, between
  `TheText` and `GxtErrorString`. text.h already declared them `extern "C"`.
- **FileLoader_overlay.cpp** (bcc0d8-bd00f8): `gpLoadedBuildings` and `gNumLoadedBuildings` are swapped from
  Android's order. The original has the count first.
- **ProjectileInfo.cpp** (c89110-c89628) and **conversations.cpp** (9691b0-969a3c): Camera.h is included ahead of
  what brings in handlingMgr.h. The original has `MIN_HORIZONTAL_ACCEL` first among the header constants.
  conversations.cpp also defines `CPedToPlayerConversations::m_State` first, because the original has it after the
  arrays (969a20).
- **TimeCycle.cpp** (b79e30-b7cb28): `m_bExtraColourOn` and `m_NumBoxes` are defined first. The original has them
  after the arrays (b7c480, b7c484).

**Two rows placed before were too long:**
- **SurfaceTable.cpp's** row (b79538) ran 0xa5c bytes, to b79f94, over TimeCycle's first 0x164 bytes, as its
  `SurfaceInfos_c` had Android's 209 surfaces. The original's TimeCycle code reads its globals from b79e30, which is
  `g_surfaceInfos` + 0x8f8. 0x90 + 179 * 12 is 0x8f4, and 179 is `NUM_SURFACE_TYPES`, so on PC the array has that
  many. Android has 30 more. The row is now 0x8f8 bytes, and TimeCycle's labels that were on it are in asm again, as
  `00b79e30_ZN10CTimeCycle30m_BrightnessAddedToAmbientBlueE.asm`, until data-rows.py placed them.
  `.bss` is zeros, so the overlong row had matched.
- **cheat.cpp's** header-constant row (969194) took the unlabelled byte at 9691b0, which is conversations.cpp's
  `m_bPositiveReply`. It's now 28 bytes long.

The split is a script in datall's scratch (split.py): it shortens a row and gives the bytes after back to asm, with
their labels. After that, data-rows.py runs as usual.

**Gates:** see the pull request. data-coverage.py: `.bss` 0xe3af7 bytes in 94 files before, 0xd4d60 in 87 after.
