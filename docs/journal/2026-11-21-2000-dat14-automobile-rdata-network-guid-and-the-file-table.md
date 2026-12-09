# 2026-11-21: dat14, Automobile.cpp's .rdata, network.cpp's GUID, and the table of what's left (#2746)

**Done:**
- **Automobile.cpp (870fc0-8710d0):** after hdr's #3720 put GAME_AIR_RESISTANCE_MASS in handlingMgr.h, the file's
  `.rdata` had the original's values but in another order, and it lacked one 1.0f. The original's order is Android's
  definition order: Automobile.cpp:87-88, the hydraulics' 500-513, the moving collision's 861-868, 2418, 2815-2819,
  3645-3648, 4328-4330, 4587-4588, CAR_STEER_SMOOTH_RATE (5655) with PC's three mouse-steering constants after it,
  the tank's 6863-6869, then 7167-7168, 7246-7249, 7308-7312, 7751-7757 and 8315. They're one block at the top, as
  symptom 2026-11-21-0118 says.
  - The missing 1.0f is Android's TOWTRUCK_OFFSET_Z (7310), at 8710a4. Nothing reads it, so it has external linkage
    (K), as DamageMgr's and Ped's unread constants have (#3727).
  - TANK_ELEVATE_MAX and MIN are written as `35.0f * PI / 180.0f` and `-7.0f * PI / 180.0f`, the file's DEGTORAD
    expanded: the block comes ahead of the macro. Android's literals (0.6108653f, -0.122173056f) are one bit off in
    the last place.
- **network.cpp (866e40):** the GUID {CB0355D0-E1FB-11D2-8165-006097D95162}, which no header or library under deps/
  has, is defined ahead of the includes as an external `const GUID` named from its place. cl writes it first in the
  file's own `.rdata`, ahead of the header constants, as the exe has it. The three zeros before it go into
  NetworkPC.cpp's string row, as its slot.
- **docs/data-left.md:** every asm data file left, with its owner and why it stays. docs/data-map.md is generated, so
  the table is on a page of its own.
