# 2026-11-19: hd59, the front end's and the animation groups' tables of `.data` from source (#2746)

**Done:**
- **Units with only data:** `build.data_sources()` links a unit that has a file in `config/data/` (only its header
  line at first) for its data alone, and data-coverage.py and data-rows.py take it as a placed source.
- **Menus.cpp** (new, as Android's and the DWARF's: `Menus.cpp:34`) defines `aScreens`, the 44 menu screens (8ce008,
  0x26d8 bytes), with the values read from the original's `.data`, as PC's screens aren't Android's; the action, text
  kind and screen values are written with Menus.h's names.
- **AnimManagerData.cpp** (new, Android's unit) defines the descriptor and name arrays and
  `CAnimManager::ms_aAnimAssocDefinitions` (118 of 145 set, Android's groups) in the original's order, 8a7788-8ac158
  (0x49d0 bytes), with `aBONETAG_ENUM_TAB` after them. PC's arrays aren't in Android's order, and seven sets no
  definition uses have no Android counterpart: they're named from their animations with `// real name unknown`
  comments. The sets of six and five names (8a8ccc, 8a8dd4) are one array each, as a single array of 54 or 85 came out
  8-aligned and moved everything after it by 4 bytes: cl aligns an array that large. The ids AnimManager.h doesn't name
  are in a local enum with Android's values (in the header they clash with TaskGangs.cpp's own names).
  **AnimManagerData_overlay.cpp** (new) defines `aStdAnimations` (8d0f90), Android's 191 names, the same on PC.
- **Radar.cpp** defines `airstrip_table` and `RadarBlipSpriteFilenames` (Android's) before `CRadar::m_radarRect`: its
  row moved by hand from 8d0920 to 8d06e0 (592 bytes), with its labels and its strings' aliases.
- **Frontend.cpp** defines `FrontEndFilenames` (8cdf28, Android's). Its `bBriefHistoryAllowedToUpdate` is now a static
  of `PrintBrief`, its only reader: a file's own `.data` is one section and function statics are COMDATs, so a global
  the original has between `PrintStats`'s statics and `DrawBackground`'s (8cdff9) can't share a section with
  `FrontEndFilenames`. The code is the same (try-func.py --all 0 failed).
- `data-rows.py rdata` (twice) and `data-rows.py data` placed the strings these point to and the tables, with the small
  sections of other files they already found (`_$S2` guards, `CReplay::bReplayEnabled`, streaming's memory values,
  rpuvanim's and baworobj's free list sizes, header constants).

`asm/data`: 0xe712 bytes in 110 files to 0x6db5 in 97 (data-coverage.py). `asm/rdata`: 0x32f2 bytes in 108 files left.

**Learned:**
- data-coverage.py finds a table with string pointers as the original's while its strings are still in asm/, by their
  bytes, but the link sends the pointers to the object's own copies: run `data-rows.py rdata` before `data`, with a
  build between. Some strings still need an alias to the asm's label (aStdAnimations's, `knife_1` and `sword_1`, which
  the original has 16-aligned), which `--aliases` doesn't write as their bytes are found: aliases from the replaced
  asm's `dd offset` lines did it.

**Next:** the bone positions (8d13a8), VehicleModelInfo's lists (8a6468), `CCutsceneMgr::ms_useCutsceneShadows`
(8ac158), the radar and texture name tables left, Camera's and Physical's value runs.
