# 2026-11-20: dat3, `.bss` of MemoryMgr, occlusion and VisibilityPlugins (#2746)

**Done:** three sections defined in the original's order and placed by `data-rows.py bss`, with two header-constant
sections that came out right on main: script7.cpp (a957ac) and Trailer.cpp (c1cb18). 0x60c0 bytes and three asm files
went. No header changes.
- **MemoryMgr.cpp** (c87b10-c87c5c):
  - Android's `m_bMallocHintDebugging`, `m_minLargeAllocation`, `m_largeAllocation` and `m_idCapture` are defined. They
    are the 16 bytes at c87b20, between `m_id` and `m_blocksUsed`. Nothing reads them, so their order among themselves
    isn't known.
  - `memoryMgrUnreferencedWord` is a placeholder for c87b10 under #3299. The section is 8-aligned for `gMainHeap`
    (c87b40), so it starts there, 4 bytes ahead of `m_pBlockArray`.
  - MemoryHeap.cpp's row gives up those 4 bytes of its fill (12 to 8), and the asm file now starts at c87b10.
- **occlusion.cpp** (c73ca0-c799b0):
  - Android's `gFaceFacingCamera[8]` is c73cb8, between `gOccluderCoorsValid` and `NumActiveOccluders`, where
    Android defines it.
  - `occlusionUnreferencedWord` is the recurring 4 unread bytes at c785f0, before the header constants.
- **VisibilityPlugins.cpp** (c88020-c88258):
  - `ms_pCamera` and `ms_pCameraPosn` are defined the other way round.
  - Placeholders for c88048 (between `ms_vehicleLod0RenderMultiPassDist` and `ms_pCamera`) and c88054 (the
    recurring slot).

**Not done:**
- **gamelogic.cpp and carctrl.cpp.** With Android's members declared, both sections come out as the original's
  (`bss-order.py`), but the declarations move count-fragile functions:
  - gamelogic.h's three statics move Camera.cpp's 51b850;
  - carctrl.h's two statics, with `gpTestCar` and `gpPhysicsCar` defined, move carctrl.cpp's 430050, 4341c0 and 435830.

  They need a set of backed moves that lands every unit in its window (`count-windows.py`). The drafts are dat2's
  ed_gamelogic.py and, for carctrl, the definitions last to first with the two Miami Vice statics after
  `bCarsGeneratedAroundCamera`.
- **weather, specialfx, font, Vehicle:**
  - weather.cpp's and specialfx.cpp's orders are far from ours, with header inlines involved;
  - font.cpp needs `CFont::Size` and the members around it defined;
  - Vehicle.cpp has `gpClumpToAddTo` in another file's section (c1cb58) and 12 unknown bytes at c1cc20.

**Gates:** see the pull request.
