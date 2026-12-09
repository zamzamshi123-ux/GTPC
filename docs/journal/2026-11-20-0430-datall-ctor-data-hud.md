# 2026-11-20: datall, globals built by inline constructors, and the `.bss` of hud and Vehicle, PedAttractor's `.rdata` (#2746)

**Done:**
- **pathfind.cpp:** Android's `CNodeAddress EmptyNodeAddress;`. cl 13 folds CNodeAddress's inline constructor (it sets
  `Region` to `EMPTY_NODE_REGION`) into `.data` as `ffff 0000`. That's the file's whole `.data`, 8a5f44, with no
  `.CRT$XCU` entry, as the original has it.
- **World.cpp:** Android's `CWorld::SnookerTableMax` and `SnookerTableMin`, with Android's values, are defined after
  `SPRAY_ALPHA_CHANGE`. The CVector constructor is folded the same way, and the original has them right after it
  (8cdef4-8cdf0b).
  - The file's `.data` row (8cdeec) grew at its end, from 8 bytes to 32. data-rows.py doesn't do that, so it's done by
    hand: the row's size, the six labels of `asm/data/008cdef4_ZN6CWorld15SnookerTableMaxE.asm` as rows of
    config/labels on the row's base, and the asm file and its link.txt entry gone.
- **hud.cpp** (baa388-bab214): reordered last to first by the original's addresses. The first sweep had missed the
  file: reorder.py took a definition with a trailing `//` comment for something else (`nStatMaxValue`,
  `fStatValue`). The comment over the PC-only labels' names now names all three.
- **Vehicle.cpp** (c1cb58-c1cdac): the file's `.bss` is one block, defined last to first. The `.CRT$XCU` entry
  (8a55b8) and `.rdata` follow. It has Android's definitions that were in asm: `m_aSpecialHydraulicData`,
  `bDisableRemoteDetonation`, `bDisableRemoteDetonationOnContact`, `m_bEnableMouseSteering`, `m_bEnableMouseFlying`,
  `m_nLastControlInput`, `m_aSpecialColVehicle`, `ms_forceVehicleLightsOff` and `s_bPlaneGunsEjectShellCasings`.
  - `gpClumpToAddTo` is the file's first `.bss` (c1cb58), not another file's, as dat3 had thought.
  - Two unread runs are placeholders under #3299: the word at c1cb5c and the 12 bytes at c1cc20.
  - Android's four zero CVectors (`s_TornadoGunPos`, `s_SeaSparrowOrdnancePos`, `s_TornadoOrdnancePos`,
    `s_RCBaronOrdnancePos`) were defined next to their uses. They now go in the block too. cl puts a zero CVector
    with a folded constructor after the plain globals, in definition order, not last to first.
  - Camera.h is included before Vehicle.h, which brings in handlingMgr.h.
- **PedAttractor.cpp's `.rdata`** (86c3dc-86c538): `CPedShelterAttractor::ms_iMaxSlots` moves next to the shelter's
  floats. The original has each attractor's `ms_iMaxSlots` ahead of its own floats. Ours had the shelter's ahead of
  the ATM's. dat4 saw zero dwords where Android has a `const int`; the original has the values (5, 1, ...), so
  nothing was missing.
- **PedIntelligence.cpp's `.rdata`** is left: the original has const floats there that ours writes as literals
  (2.5, 4.0, 2.0, 0.05, 0.3, -0.5, 0.1, 5.0 after the attractor scanner's periods).
- **The second sweep**, with the trailing-comment fix, went over the 41 files the first one hadn't fixed. hud.cpp was
  the only new one.
- **conversations.cpp's and ProjectileInfo.cpp's `.CRT$XCU` entries** (8a4160, 8a5954) and their `.rdata` header
  constants (8594a0, 872bdc) are the original's since #3519, which included Camera.h first, so data-rows.py placed them
  too.

**Gates:** see the pull request. data-coverage.py on 8b0984c97 before and after: `.bss` 0xd4d60 bytes in 87 files to 0xd3c80 in 85, `.rdata` 0x175e in 79 to 0x15e2 in 75, `.data` 0x1e87 in 60 to 0x1e17 in 55.
