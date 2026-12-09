# 2026-11-19: hd69, osw.cpp's, IKChain.cpp's and TempColModels.cpp's `.bss` placed (#2746)

**Done:**
- **osw.cpp** (c8cf68-c92164, then its statics to c92474): its 43 plain globals, which were externs with asm labels, are
  defined ahead of the code, from the original's last (`bMultipleMonitors`, c92118) to its first (`windowsVersion`,
  c8cf68). Under the precompiled header that gives the original's order. `Camera.h` is included first for
  `MIN_HORIZONTAL_ACCEL`'s place among the header constants.
  - What each label is comes from the code that reads it.
  - `PC_Scratch` is 16384 bytes on PC (c8e0c8-c920c8): MemoryMgr's scratch heap over it is that long, and Renderer's
    offsets into it are bytes. It's defined as MemoryMgr's `uint8[16384]`; Android has `int[16384]`.
  - The 4 bytes at c920f8 and c92100 and the 12 at c9210c are read by nothing. They're placeholders with names from
    their place (`oswUnreferencedWord1`, `oswUnreferencedWord2`, `oswUnreferencedWords`).
  - `gUserTracksDir`, `gGalleryDir` and `gUserFilesDir` (c92168-c92468) are only read by InitUserDirectories,
    `nPadsEnumerated` (c92468) only by diPadEnum and `bWindowResized` (c9246c) only by MainWndProc. The original has
    them after the file's section ends at c92164 (after `gamma` and `AllValidWinJoys`), each in a section of its own,
    the way a function's statics are. They're made those functions' statics.
- **IKChain.cpp** (c1542c-c15f60): `bTestReturnFromLookAt` (Android's local of LookAt, which PC reads from memory) is
  LookAt's static. As a function's static it gets a section of its own at c1542c, and the file's section starts at
  c15430 with `g_ikChainMan` 8-aligned at +0x18, as cl gives it. So the original's IKChain section was 8-aligned after
  all, and 2026-11-19-0130's 4-aligned `g_ikChainMan` was the static's 4 bytes.
- **TempColModels.cpp** (9689fc-969000): `ms_colModelCutObj` is declared `__declspec(align(4))` in TempColModels.h,
  tagged FAKEMATCH (#3377). The file's section does start at 9689fc, with its own `MIN_HORIZONTAL_ACCEL` (set by its
  849450) first, so the array really is at +0x34.
- `data-rows.py bss` placed 9 sections in 3 runs, 0x6644 bytes of `asm/bss`.

**Learned:**
- **`__declspec(align(4))` on the definition doesn't 4-align a dynamically initialised static member. On its in-class
  declaration it does.** It does work on the definition of a plain global or a POD array. Nothing else tried gives the
  4-aligned array: the element type incomplete at the declaration, `[]` in the class, a typedef'd array,
  `#pragma pack` round the class, the types in the precompiled header (#3377).
- An inline member defined out of the class and after the `.cpp`'s definitions doesn't touch the statics it reads
  first. Before them it does, the same as one in the class.
- protCheck.cpp's section (c8cdcc-c8cee8) has its header constants ahead of `trapDisplay`/`triggerDisplay`, with 0x80
  bytes nothing reads after them (c8cee8-c8cf68). That's not done.

**Gates:** see the pull request.
