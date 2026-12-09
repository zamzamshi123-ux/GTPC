# 2026-11-20: datall, the `.bss` of Frontend and WaterLevel, and the blockers of what's left (#2746)

**Done:**
- **Frontend.cpp** (ba6728-ba8268): Camera.h is included before what brings in handlingMgr.h, and Android's
  `bool gbModelViewer;` is defined. Camera.cpp and train.cpp read it, and it's the section's first byte (ba6728).
  - A first try made it a "real name unknown" placeholder word. try-func.py --all caught that: `?gbModelViewer@@3_NA
    went to ?frontendUnreferencedWord@@3HA` in train.cpp's ProcessControl and Camera.cpp's CamControl.
  - So a placeholder needs that check: the address may be a global that other units read under its real name.
  - Its `.rdata` constant (8651a8) and `.CRT$XCU` entry (8a4bd4) are placed with it.
- **WaterLevel.cpp** (c1f950-c278e0, 0x7f90 bytes): the file's `.bss` was in five places, three of them `extern "C"`
  blocks. It's now one block before `WaterLevelInitialise`, defined last to first by the original's addresses.
  - `TEXTURE_ADDWAKEU`/`V` were declared `extern` and left to the asm. They're defined in the block now.
  - Two unread runs are placeholders under #3299: c228c0-c228d3 and c228e0. Both are in the file's own section, and
    no other file's code refers to them.
  - `m_aVertices` and `VecForWaterNormalCalculation` stay where they were. They're dynamically initialised, and come
    after the header constants in the order they're met.

**A third sweep** included Camera.h first and then reordered 22 more files. Only Frontend.cpp came out in order.
WaterLevel.cpp was by hand: reorder.py doesn't see definitions inside `extern "C"` blocks.

**What blocks the rest:**
- **Header inlines (#3382).** A name an inline in the class's header reads comes last of the plain globals:
  - PC_PlantsMgr.cpp: `m_scanCode`, read by `AdvanceCurrentScanCode` and `GetCurrentScanCode`;
  - PointLights.cpp: `NumLights`, read by `InitForFrame`;
  - tag.cpp: `GetNumTags` and `GetNumTagged`;
  - Renderer.cpp: `m_loadingPriority`;
  - Clock.cpp, FileMgr.cpp (`ms_dirName`), TxdStore.cpp (`ms_pTxdPool`), Game.cpp (`currArea`), loadingscreen.cpp
    (`m_bActive`), stuntjump.cpp (`m_iNumJumps`), weather.cpp (`Rain`), Draw.cpp (`ms_fAspectRatio`), entryexits.cpp,
    CutsceneMgr.cpp and CutsceneMgr_overlay.cpp (`ms_pCutsceneObjects`), CustomCarEnvMapPipeline.cpp
    (`fakeEnvMapPipeMatData`).

  The maintainer's rule keeps those bodies in their class's own files, so these sections wait.
- **PC_PlantsMgr.cpp's `tex_gras07Si`** is at c09174, after the file's function statics and ahead of
  PC_PlantsMgr_overlay.cpp's header constant. So it's the overlay file's global, not a static of PC_PlantsMgr.cpp's.
  Moving it there changes 27 bytes of PC_PlantsMgr.cpp's code (at 5dd0b1), as cl treats an external differently from
  a static. Left as it is.
- **eecdstream_osw.cpp:** the original has `streamCreateFlags`, `streamingInitialized`, `overlappedIO`, the request
  queue and `gpReadInfo` at the end of `.data` (8e3fe0-8e3fff), and the rest in `.bss` from 8e4000. Ours has them all
  in `.bss`.
- **RealTimeShadow.cpp:** 8d5208-8d5217 (1, 130.0f, 0.8f, 1) sits before the file's function statics, so it's likely
  the file's own `.data`. Nothing placed reads it, and Android has no such globals, so it isn't named.
- **Count windows:** gamelogic.cpp and carctrl.cpp (dat3's drafts) and handlingMgr.h's `GAME_AIR_RESISTANCE_MASS`.
  Not attempted.

**Gates:** see the pull request. data-coverage.py on 63dd96bd2 before and after: `.bss` 0xd4d60 bytes in 87 files to 0xcb290 in 85, `.rdata` 0x175e in 79 to 0x1732 in 75, `.data` 0x1e87 in 60 to 0x1e3b in 57.
