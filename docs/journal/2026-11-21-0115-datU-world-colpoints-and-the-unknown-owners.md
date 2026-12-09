# 2026-11-21: datU, World.cpp's two col point arrays, and who owns data-map's "(unknown)" bytes (#2746)

**Done:** World.cpp's `.bss` grows at its end by 0xb00 bytes (b9acd0-b9b7d0) to take Android's two `CColPoint[32]`
arrays:
- `CWorld::m_aTempColPts` (Android's World.cpp:95) at b9acd0;
- `gaTempSphereColPoints` (World.cpp:3265) at b9b250.

Both were already declared (the class member, and `extern "C"` in World.h) and read through config/aliases. The
section's row in config/data/Game/Core/World.csv grows from 123176 to 125992 bytes, the asm labels inside go to
config/labels, and `asm/bss/00b9acd0_unk_b9acd0.asm` is gone.
- **Order:** both arrays come after the file's dynamically initialised statics (`ms_listObjectsWithControlCode` ends at
  b9acd0), in definition order, as the original has them.
- **No initialiser:** CColPoint's constructor is an empty inline, so cl folds it and adds no `.CRT$XCU` entry. The
  original has none either: World.cpp still has its 12 initialisers.
- **Where they sit:** the first array goes right after `ms_listObjectsWithControlCode`, and the second goes ahead of
  `TestSphereAgainstSectorList`, at Android's place.
- **data-map.py's readers:** they had given b9b254-b9b7d0 to Camera.cpp. Those bytes are the inside of
  `gaTempSphereColPoints`, which Camera.cpp reads as `[0].GetPosition()` and `GetNormal()`.

**The "(unknown)" bucket** (0x3d80 bytes on 0b182305c):
- **The commons area** (c9b0a8 on, 0x28c0): RenderWare's D3D9 driver commons and the CRT's.
- **Runs nothing placed reads** (0xdc8).
- **Runs several units read** (0x6d9). Most of them are elements of arrays and structs in files #3642 places (Pad,
  cheat, Gangs, skeleton's `Scene.camera`).

The owner table, with the evidence for each run, is on #2746. Two findings that change what's blocked:
- **c0afe0-c0b030** is PedIntelligence.cpp's `CDecisionMakerTypes::m_types[20]`, `ScriptReferenceIndex[20]` and
  `m_bIsActive[20]` (Android's PedIntelligence.cpp:1690-1692). data-map's `count` labels there are array elements.
  - The original has Android's definitions reversed, ahead of `m_pPedDecisionTypes`. With the CDecisionMakerTypes
    constructor in PedIntelligence.h (Android has it there too), that order only comes out if the original's
    precompiled header held PedIntelligence.h. It stays `inlines`.
- **Three copies of one table:** 8cc318, 8ccff8 and 8cd468 each hold the same table of 26 pointers to debug-menu
  strings ("Selected" ... "do-nothing", 862f98-8630dc). They come from a header-defined `static char *[]` that nothing
  reads. Android and libGTASA have none of these strings, so the table has no name.
- **BulletInfo.cpp's `pTempStrings`:** 872b18-872b4c and 8d60e8-8d6104 are Android's
  `char *pTempStrings[7] = {"Head", ...}` (BulletInfo.cpp:28).
- **fluff.cpp's scroll-bar data:** 8d5890-8d5b98, its font and messages.
