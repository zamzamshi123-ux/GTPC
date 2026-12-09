# 2026-11-30: (mint) magic numbers: text, network and the small directories (#4544, part of #4452)

## Done

All new names are marked `// real name unknown`:
- `Text/text.h`: `MISSION_TEXT_NAME_LENGTH` (8: KeyStem, LoadedMissionTextName and the loops that clear and read
  them), `MAX_MISSION_TEXT_OFFSETS` (200), `CD_ERROR_TEXT_LENGTH` (255), `GXT_HEADER_SIZE` (4), `GXT_MAIN_FILE_SIZE`
  (0x58000, the size Load hands CMissionTextOffsets::Load), `GXT_STRING_LENGTH` (550), `GXT_ERROR_STRING_LENGTH` (25)
  and `GXT_ASCII_STRING_LENGTH` (256). text.cpp's language switches use Frontend.h's `LANGUAGE_*`, the chunk tags
  compare `sizeof(Head.Type)` characters, and the upper-casing subtracts `'a' - 'A'`.
- `Text/messages.h`: `MAX_NUM_PREVIOUS_BRIEFS` (20), `MAX_MESSAGE_LENGTH` (400; the Add functions' test strings are
  twice it) and `MAX_CUT_STRINGS` (8). messages.cpp's key loop runs to controllerconfig.h's
  `NUM_OF_CONTROLLER_ACTIONS` (59 on PC) and ClearThisBigPrint's to `NUM_BIG_MESSAGE_ROWS`.
- `Network/NetMessages.cpp`: ApplyPanelDamageToCar's shifts and masks are DamageMgr.h's `DT_PANEL_STATUS_BITS` and
  `DT_PANEL_STATUS_MASK` through two local macros, `PANEL_SHIFT(Panel)` and `PANEL_STATUS(Panels, Panel)`.
- `Maths/matrix.h`: `COMPRESSED_MATRIX_SCALE` (127, CCompressedMatrixNotAligned). `Maths/Rect.h`:
  `RECT_EMPTY_EXTENT` (1000000, CRect::Init).
- `jpeg/jpeg.h`: `JPEG_BYTES_PER_PIXEL` (4: the game's libjpeg is patched to RGB_PIXELSIZE 4, which jpeglib.h here
  doesn't declare). IJG's libjpeg itself is left alone.
- `skeleton/skeleton.cpp` (skeleton.h is `mcore`'s): RsInitialize's `RS_DEFAULT_SCREEN_WIDTH/HEIGHT` and
  `RS_DEFAULT_MAX_FPS`, `RS_RESOURCE_ARENA_SIZE` (4 MB), and the preset views' `PRESET_VIEW_LINE_LENGTH` and
  `PRESET_VIEW_NUM_VALUES`.
- `Buildings/IplStore.h`: `IPLDEF_NAME_LENGTH` (18). `VU/CustomGrassPipe/PlantSurfPropMgr.h`:
  `PLANTSURFPROP_NUM_PLANTS` (3).

About 120 literals.

## Decided

- Neither Android's text nor libGTASA's DWARF names any of these (the DWARF's enumerators were searched for each
  value), so every new name is ours.
- A loop bound stays a define, not a `sizeof`: `i < sizeof(x)` compares unsigned where `i < 4` compares signed,
  which can change the jump. `sizeof` is used only where the value is a size argument (`strncmp`, `memset`) or the
  comparison is `!=`.

## Next

- `CIplStore::GetSize()`'s 256 is ColAccel.h's `MAX_IPLDEFS`, which IplStore.h doesn't include; adding the include
  to a header would change what its readers parse, so a comment says so instead.
- The Pipes' (`mren`'s) `m_PlantData` loops can use `PLANTSURFPROP_NUM_PLANTS`.
- Left as data: text.cpp's upper-case tables and GxtCharToAscii's character runs (commented), messages.cpp's colour
  tables, skeleton.cpp's key tables, Shoemake's EulerAng.cpp.
