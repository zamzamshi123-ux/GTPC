# 2026-11-19: hd68, pickups.cpp's, BoneNode.cpp's and Coronas.cpp's tables from Android (#2746)

**Done:**
- **pickups.cpp** defines Android's `AmmoForWeapon_OnStreet[47]` (its values the original's) between
  `CPickups::DisplayHelpMessage` and `aWeaponDisplay`, as Android does: the file's `.data` whole (8a5f48-8a6160). The
  array is 8-aligned (the 7 zeros after `DisplayHelpMessage`), and it keeps the C++ name the code had declared.
- **BoneNode.cpp** defines Android's `BoneNodeManager_c::ms_boneInfos[32]` (8d26d0-8d2bd0, 0x500 bytes), the
  original's values. It was the "0x4fc-byte run after population's data": the table starts at 8d26d0 (16-aligned, its
  first row's `boneTag`/`parentBoneTag` the asm's `unk_8d26d0`/`unk_8d26d2`), right before BoneNode.cpp's function
  statics (8d2bd0). Population.cpp's `.data` ends at 8d26cc.
- **Coronas.cpp** defines Android's `RandomWindowVals[64]` after the flare definitions: it is the 0x80 bytes at 8d4fa8,
  the last of the file's `.data`, 8-aligned (the 4 zeros at 8d4fa4). So the "0xc4 bytes after Coronas.cpp's section"
  are Coronas.cpp's own (0x84 of them; the rest is `RandomSeedRandomiser`, placed already). Nothing on PC reads it. The
  placed row grew by hand (1620 to 1752 bytes), and `asm/data/008d4fa4.asm` and its entry in config/link.txt are gone.
- `data-rows.py data` placed pickups.cpp's and BoneNode.cpp's sections.

`asm/data`: 0x3759 bytes in 89 files to 0x2fbd in 88 (data-coverage.py, on aa88951bf). `asm/rdata` unchanged (0x1e96
in 99).
