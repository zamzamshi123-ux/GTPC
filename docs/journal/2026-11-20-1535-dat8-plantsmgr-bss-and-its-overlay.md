# 2026-11-20: dat8, PC_PlantsMgr.cpp's `.bss`, with Initialise and the grass helpers in its overlay (#2746)

**Done:** PC_PlantsMgr.cpp's `.bss` (c03980-c09168, 0x57e8 bytes) and the 4 bytes of PC_PlantsMgr_overlay.cpp's at
c09174 are the original's and placed. Two asm/bss files are gone.

**How (dat7's lead 7):** `tex_gras07Si` (c09174) comes after PC_PlantsMgr.cpp's function statics, which a definition in
that file can't give. It's the overlay's first global instead
([2026-11-20-1535](../symptoms/2026-11-20-1535-a-global-after-a-files-function-statics-is-the-next-files.md)):
- CPlantMgr::Initialise, which writes it, is at 5dd910, after the overlay's ReloadConfig;
- the static helpers it calls (ReadGrassClump, ReadGrassTexture, setGrassMaterial, setGrassMaterials,
  copyAtomicGeometry, setGeometryPreLitLum and loadGrassModelSet, 5dd040-5dd370) come right before the overlay's
  first function, after PC_PlantsMgr.cpp's last (Update). Initialise calls loadGrassModelSet with its arguments in
  `ecx` and `eax`, which cl only does for a static of the same object. decompiling.md took that to mean the two files
  were one object, but their `.bss` sections are separate, each with its own header constants.

So these eight functions and `tex_gras07Si` move to PC_PlantsMgr_overlay.cpp. They compile to the same bytes there.
Their rows move to the overlay's files in config/matched/, config/aliases/, config/data/ (the 19 strings only they use)
and config/labels/, and functions.csv files them under the overlay. The overlay includes Streaming.h, TxdStore.h and
handy.h for them.

PC_PlantsMgr.cpp's original order is Android's definitions, not reversed. So all fifteen plain ones get zero
initialisers (`= 0`, `= NULL`, `= {NULL}` for the arrays, class K, #3296), as dat7 did for Pools.cpp. The constructed
ones (`m_AmbientColor`, `m_LocTrisTab`, `m_ColEntCacheTab`) were already in place after the header constants.
`data-rows.py --grow` moved the overlay's row to `tex_gras07Si`.

**Gates:** see the pull request. data-coverage.py before (main, ef0a84516) and after: `.bss` 0xedfc bytes in 39 files
to 0x9610 in 37.
