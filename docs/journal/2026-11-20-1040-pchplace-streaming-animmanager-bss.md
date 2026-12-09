# 2026-11-20: pchplace, streaming.cpp's and AnimManager.cpp's `.bss` under the real precompiled header (#3382, #2746)

**Done:** with Streaming.h and AnimManager.h precompiled (#3573), both files' `.bss` follows their definitions, and
`data-rows.py bss` places them. Clock.cpp's and FileMgr.cpp's `.bss` came with them, with no source change (pchbss
foresaw Clock.cpp's).
- **streaming.cpp (8e48a0-965524, 0x80c84 bytes):** the plain definitions are gathered at the top in the reverse of the
  original's order. timeBeforeNextLoad, timeBeforeNextGangLoad and CurrentGangMemberToLoad moved up from
  StreamZoneModels.
  - `ms_imageSizes` and `ms_interiorImageOffsets` are PC's too. Nothing reads them, but their 32 bytes are the gap
    between `ms_imageSize` (8e4c68) and `ms_imageOffsets` (8e4c8c). They keep Android's definition order, which puts
    them there.
  - Android's `sorted`, `numberOfEntries` and `hasSortError` are gone, with `CompareRequest` and `SortRequests`. Nothing
    in libGTASA calls `SortRequests`, and functions.csv has no such function. The file's `.bss` is the other
    definitions with only alignment between them (each 4-byte gap is ahead of an array that is 8-byte aligned, the same
    as in our object), so the three globals have no room. A comment says so where they were.
- **AnimManager.cpp (b4ea28-b5eb58, 0x10130 bytes):** `ms_aAnimAssocGroups`, `ms_numAnimBlocks` and `ms_numAnimations`
  are defined in the reverse of Android's order.
  - Init_overlay.cpp's CAnimManager::Initialise and FileLoader_overlay.cpp's LoadPedObject used to reach
    `ms_numAnimBlocks` and `ms_numAnimAssocDefinitions` through the asm's labels (`ifpFilesAllocated`,
    `animationStyleCount`), because try-func checks a reference to another file by name. With the section placed,
    the real names are the original's. So both functions are now Android's text: Initialise sets the members, and
    LoadPedObject calls `CAnimManager::GetNumAnimAssocDefinitions()`. Their externs and the five config/aliases rows
    for those labels are gone. Init_overlay.cpp's count-fragile 5bd830 still matches with its two externs removed.
- **Clock.cpp (b70144) and FileMgr.cpp (b71a60):** placed as they were.

**Gates:** see the pull request. data-coverage.py's `.bss`: 0xbf9ac bytes in 70 files before, 0x2eac4 in 66 after.

**Next:** the other #3382 files of docs/data-map.md.
