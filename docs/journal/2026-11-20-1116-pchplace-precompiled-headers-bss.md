# 2026-11-20: pchplace, the `.bss` of thirteen files whose headers are now precompiled (#3382, #2746)

**Done:** these files' headers are in the real precompiled header (#3573), so their inlines no longer touch the files'
statics first. Each file's plain `.bss` definitions are now in the reverse of the original's order, and
`data-rows.py bss` places them: 0xb410 bytes in 13 files. Twelve asm/bss files are gone, and two more are new pieces of split ones.

| file | range |
|-|-|
| entryexits.cpp | 96a720-96a7fc |
| shopping.cpp | a97258-a9a888 |
| stuntjump.cpp | a9a888-a9a8bc |
| tag.cpp | a9a8c0-a9ad94 |
| CutsceneMgr.cpp | b5eb58-b5f878 |
| Renderer.cpp | b745c0-b7687c |
| Timer.cpp | b7cb28-b7cb8c |
| loadingscreen.cpp | bab268-bab378 |
| CustomCarEnvMapPipeline.cpp | c02d18-c02d38 |
| Draw.cpp | c3ef98-c3efb8 |
| PointLights.cpp | c3f050-c3f860 |
| specialfx.cpp | c7c5a8-c803e8 |
| TxdStore.cpp | c88004-c88020 |

A dynamically initialised array (one with a constructor) keeps its place. Those are laid out in the order they're
first met, after the header constants, and they were already in the original's order.

Some files needed more than a reorder:
- **shopping.cpp:** Camera.h is included right after shopping.h, as datall did for other files. The original's
  `MIN_HORIZONTAL_ACCEL` comes before handlingMgr.h's constants (a9a7f4).
  `ms_shopType`, which has no label, is the dword at a9a7d4.
- **Timer.cpp:** `struct TimerDefinition` goes above the definitions, as `timerDef` is now with them.
- **loadingscreen.cpp:** `m_bForceShutdown`, which has no label, is bab31b.
- **Draw.cpp:** `Drawn` and `NotDrawn`, which have no labels, are c3efb0 and c3efac.
- **specialfx.cpp:**
  - Its plain definitions were spread over the file. They are now one block after `CLightFxs::m_aLightFxArray`.
  - The file's own `CLightFxs` gets Android's two other members, `NumActiveLightFxs` and `backBufferRas`. Nothing on
    PC reads them. The original has a dword with no label for each, at c7c6d0 and c7c708, and which is which isn't
    known.
  - The class is local to specialfx.cpp, so no other unit's count moves.

**Left, and why:**
- **Pools.cpp:** Pools.h isn't in the precompiled header, so its inlines still decide the order. No definition order
  changes it.
- **Game.cpp:** Entity.h's `IsInCurrentArea` touches `CGame::currArea` first. Entity.h isn't precompiled, so
  `currArea` comes out last.
  - The rest would have fit: `CGame::aDatFile[32]` at b728ec, which no file defines yet, and Android's `gpCar` and
    `gpBoat`, the two unread dwords at b72918 and b7291c.
- **PC_PlantsMgr.cpp:** the original has `tex_gras07Si` at c09174, after the function statics' COMDAT sections. A
  plain file-scope global can't be there. With `= NULL`, it only moves to after the file's other plain globals, still
  inside its own section. The rest of the section would come right by reversing its definitions, so it's left unchanged until this one is
  found.
- **weather.cpp:** has four dwords that libGTASA's other members (`WaterDepth`, `WaterFog`, ...) would fill. Declaring
  them in weather.h, which is precompiled, moves every unit.
- **cover.cpp and VehicleModelInfo.cpp:** their headers aren't precompiled. VehicleModelInfo.h includes Camera.h.

**data-map.py:** its "header inlines touch X first (#3382)" now leaves out the headers src/Game/precompiled.h reaches,
as their inlines touch nothing in a unit. docs/data-map.md is generated again on this tree. Only VehicleModelInfo.cpp,
cover.cpp and Pools.cpp are still marked that way.

**Gates:** see the pull request. data-coverage.py's `.bss`: 0x2eac4 bytes in 66 files before (on #3580), 0x236b4 in 56 after.

**Next:** #3382's remaining tags. Their headers can't be precompiled as the tree is:
- GenericGameStorage.h needs windows.h for `SYSTEMTIME`;
- ModelInfo.h reaches Camera.h;
- World.h isn't precompiled.
