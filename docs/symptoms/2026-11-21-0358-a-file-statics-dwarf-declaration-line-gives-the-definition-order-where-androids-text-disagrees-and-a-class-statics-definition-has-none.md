# A file static's DWARF declaration line gives the definition order where Android's text disagrees, and a class static's definition has none

Family: data

**Symptom:** a file's section has two of its globals the other way round from Android's text, so defining them as
Android does gives the wrong layout and swapping them looks like an invented order. Seen twice in datC's #3645, both
times with Android's text in the wrong order: text.cpp's case tables (`.data`, `UpperCaseTable` at 8d3038 ahead of
`FrenchUpperCaseTable` at 8d30b8), and watercannon.cpp's `WaterCannonIndexList` and `WaterCannonVertices` (`.bss`).

**Try:** read the globals' `DW_AT_decl_line` in libGTASA's DWARF, which orders the original's definitions without
Android's text (aud11, #3655). text.cpp: `UpperCaseTable` 521, `FrenchUpperCaseTable` 531, the `.data`'s order.
watercannon.cpp: `WaterCannonIndexList` 39, `WaterCannonVertices` 40, defined in that order, which under the
precompiled header's reversed `.bss` puts the vertices first (c80550) and the indices after them (c80700), the
original's layout:

```cpp
CWaterCannon CWaterCannons::aCannons[NUM_WATERCANNONS];
// Android's statics, in libGTASA's order (DWARF: WaterCannonIndexList 39, WaterCannonVertices 40; Android's text has them
// reversed); the original's .bss has the vertices first (c80550) and the indices after them (c80700-c80723)
static RwImVertexIndex WaterCannonIndexList[18];
static RwIm3DVertex WaterCannonVertices[12];
```

Only file-scope globals and statics have the line. A class static's definition entry (the one with
`DW_AT_specification`) has no `decl_line`, so libGTASA doesn't order it against the file's other definitions, and only
Android's text and PC's bytes do (aud12, #3664). TaskGoTo.cpp's `.rdata` has `g_VehicleAtRestSqr` (86fc74) ahead of
`CTaskSimpleGoTo::ms_fTargetRadius` (86fc78), which Android defines first: PC's order holds, as nothing contradicts it.
The same file's `g_PedIkDiffDot` (63) and `g_VehicleAtRestSqr` (65) are both file-scope, and ours defines them the
other way round, a layout contradiction aud12 left for the file's next holder (unmeasured). See
[11-20-2142](2026-11-20-2142-a-files-data-is-in-the-dwarfs-declaration-line-order-and-folded-constructors-come-last.md)
for reading the lines.

**Where the order shows in no section (lds6, #3671):** TaskGoTo.cpp's `g_PedIkDiffDot` (dynamically initialised, .bss
c18d48) was defined after `g_VehicleAtRestSqr` and `CTaskSimpleGoTo::ms_fTargetRadius` (.rdata 86fc74, 86fc78);
libGTASA's DWARF declares it at 63, before `g_VehicleAtRestSqr` at 65. Moved there, the `.rdata` order and the build
are unchanged, as the two go to different sections, so the DWARF's line is the only evidence and it's free to follow:

```cpp
// the cosine of 22.5 degrees, which cl works out at startup (the file's static initializer at 852840). Defined ahead of
// g_VehicleAtRestSqr, as libGTASA's DWARF declares them (TaskGoTo.cpp:63 and :65)
const float g_PedIkDiffDot = CMaths::Cos(PI / 8.0f);
```
