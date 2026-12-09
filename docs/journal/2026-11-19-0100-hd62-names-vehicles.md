# 2026-11-19: hd62, Vehicles' IDA placeholders named (#3299)

**Done:** the 95 data placeholders of src/Game/Vehicles (door, Bmx, MonsterTruck, Trailer, Transmission, Vehicle,
Automobile, Bike, QuadBike, Planes, WaterLevel, boat) have names; their rows of `config/aliases/` follow.
- From libGTASA (Android's text or DWARF, each at its file's place in the declaration order with the same value):
  door.cpp's 15 `DOOR_*` rates, Bmx's 18 `BMX_*`/`MTB_*`/`MAX_*` tweaks and `BMX_LEAN_TO_PITCH_SCALE`, Trailer's
  `TRAILER_SUPPORT_*` rates and `TRAILER_TOWBAR_OFFSET_Y`, Transmission's `CHANGE_DOWN_RATIO`/`CHANGE_UP_RATIO`
  (0.42, 0.6667), QuadBike's `QUAD_RESISTANCE_INAIR_X`, `QUAD_SPEED_DAMP_X`/`_Y`, `QUAD_SPEED_DAMPEXTRA_Y`, Planes'
  `GAME_AIR_RESISTANCE_MASS`, and WaterLevel's `AlphaSecond`, `HighLightAlpha`, `TEXTURE_SCALE_HIGHLIGHT`,
  `TEXTURE_ADDWAKEU`/`V` (DWARF statics of WaterLevel.cpp, matched by use: the second layer's alpha, the highlight's
  colour, the highlight's texture scale, the wake's texture shifts).
- Invented, each with a `// real name unknown: ... (was <placeholder>)` comment: the files' own copies of
  `BILLS_EXTENSION_LIMIT` (Bmx, MonsterTruck, Trailer, Vehicle), PC's mouse steering and flying constants (Bike,
  QuadBike, Planes), the no-plane zones' coordinates (Planes), the rotor's collision delay range (Vehicle), the
  steering squares and ProcessEntityCollision's offset (Automobile, Bike), `bMoveWheels` (Bmx, after Android's unused
  local), `bSlidingDoors` (Planes) and WaterLevel's PC-only variables and rasters.

**Learned:** the DWARF's file-scope statics have no location when they're folded, but `DW_AT_decl_line` gives their
declaration order, which is the `.data` order PC keeps: a gap in the lines is where a name the DWARF lost goes.
