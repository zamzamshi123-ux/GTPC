# 2026-11-25: #3750 (pchm2) the 17 empty-precompiled-header units aren't a separate project

**Asked:** the maintainer asked whether the 17 units that only come out in the original's function order under `/Yu`
of an empty precompiled header were a separate project: a library, or a second project with other settings. pchm found
them (#3750 comment 7148791932), and ord8 counted them as 40 of the 178 functions still out of place. They are
Matrix.cpp, AnimBlendAssociation, AnimBlendHierarchy, AnimBlendAssocGroup, AETwinLoopSoundManager, CarFXRenderer,
CustomBuildingPipeline, PC_PlantsMgr_overlay, AnimBlendSequence, RpAnimBlendClump, AEWaterCannonAudioEntity, handy,
Quaternion, VehicleAnimGroupData, font, credits and TxdLoad. The evidence weighed is the link order, the `.bss`, the
header lists that would fit, and whether the units form a subsystem.

**Baseline:** d042e0c29, `matches`. `link7.py --emulate-order --compare`: 187 of 11735 functions out of place in 82
objects. ord8's #4122 (9377a979b) landed after the measurements. It doesn't change any of the 17. Every game cl 13
unit was compiled through `build.compile_source` under each header given by `GTASA_PCH_FILE`, and counted with ord8's
`sweep.py`: own functions out of place, and `.bss` symbols against the map. The main header gives 175.

## Done

- **Link order** (`build/link7/objects.txt`, the original's object order). All 17 objects are in the game's single run
  of command-line objects, ahead of win/event.obj, protCheck.obj and osw.obj, and ahead of RenderWare and every library
  member. Each one is in its own folder's alphabetical place, between objects that need the game's precompiled header:

  | folder run in the original's order | the 17 | neighbours that need the header (functions out of place, main → empty `/Yu`; or `.bss`) |
  |-|-|-|
  | AnimBlendAssocGroup, AnimBlendAssociation, AnimBlendClumpData, AnimBlendHierarchy, AnimBlendNode, AnimBlendSequence, AnimBlendUpdate, AnimManager, AnimManagerData, CutsceneMgr, RpAnimBlend, RpAnimBlendClump | 5 | AnimManager.cpp `.bss` 0 → 1 of 7, CutsceneMgr.cpp `.bss` 0 → 5 of 11 |
  | ... AEStreamingDecoder, AETwinLoopSoundManager, AEUserRadioTrackManager, AEVehicleAudioEntity, AEVorbisDecoder, AEWMADecoder, AEWaterCannonAudioEntity, AEWeaponAudioEntity ... | 2 | AEVehicleAudioEntity 0 → 26, AEWeaponAudioEntity 0 → 4 |
  | EulerAng, Maths, Matrix, Quaternion, Vector | 2 | Vector.cpp 0 → 2 |
  | CarFXRenderer, CustomBuildingDNPipeline, CustomBuildingPipeline, CustomBuildingRenderer, CustomCarEnvMapPipeline, CustomPipelinesCommon, PC_GrassRenderer, PC_PlantsMgr, PC_PlantsMgr_overlay | 3 | PC_PlantsMgr.cpp 0 → 1, CustomCarEnvMapPipeline.cpp `.bss` 0 → 1 |
  | ... Vehicle, VehicleAnimGroupData, WaterCreatures ... | 1 | Vehicle.cpp 0 → 14, WaterCreatures.cpp 0 → 2 |
  | ... color, credits, fluff, font, glass ... | 2 | (the rest of Renderer/: weather, clouds, specialfx...) |
  | ... TexturePool, TxdLoad, TxdStore, VisibilityPlugins, handy, lights | 2 | TxdStore.cpp `.bss` 0 → 1 |

  LINK places every command-line object ahead of every library member (fin), so a library's objects would come after
  osw.obj. They don't. A VS.NET 2002 project gives LINK its own files in its file list's order, and another project's
  output (a `.lib`, or objects in Additional Dependencies) after them. So a second project's objects can't sit between
  the game's in alphabetical order. PC_PlantsMgr.cpp needs the header and PC_PlantsMgr_overlay.cpp, the same class's
  overlay file, doesn't. Vector.cpp needs it and Matrix.cpp and Quaternion.cpp don't.
- **Subsystem:** none. Every folder the 17 come from (Animation, Audio, Maths, Pipes, Renderer, RwStuff, Vehicles) has
  both kinds of unit. In libGTASA the 17 are in the same project as every other game unit: each compile unit's
  `DW_AT_comp_dir` is `C:\Projects\GTASANew\Code\AndNSight`, the names are `.../Code/AndNSight/../<folder>\<file>`, and
  they sit in Android's folder-order run of objects (config/units.csv 275-700). The exe has no game source path, PDB
  path or library name (`strings`), only RenderWare's `$Id` lines.
- **`.bss`** (scratch `bss17.py`). Each `.bss` symbol's original address is read back from the original exe through
  the matched functions' DIR32 relocations, as pch4's `origbss.py` does. Then the object's `.bss` order was compared
  under each setting:
  - The main header and the empty `/Yu` give the same `.bss` symbols in the same order for all 17, all in place. So
    the `.bss` can't choose between the two header lists.
  - With no `/Yu`, font.cpp has 5 of 10 out of place, TxdLoad.cpp 1 of 5 and credits.cpp 1 of 2. Those three were
    built with `/Yu`, as pch4 found for the game.
  - The other 14 have at most 2 `.bss` symbols each, and every setting keeps them in order, so nothing can be read from
    them.
- **Header lists**, whole game, own functions out of place (the 17 / the rest; main is 40 / 135):

  | precompiled | the 17 | the rest | units worse than main | `.bss` units changed |
  |-|-|-|-|-|
  | main's list | 40 | 135 | 0 | 0 |
  | empty | **2** | 353 | 59 (222 functions) | 18 |
  | `<rwcore.h>`, `<rpworld.h>` | 12 | 490 | 101 | 18 |
  | `<stdio.h>`, `<stdlib.h>`, `<string.h>`, `<math.h>` | 12 | 486 | 100 | 18 |

  Under the RenderWare-only and CRT-only headers, 14 of the 17 go to 0. Matrix.cpp stays at 10, and Quaternion.cpp
  and VehicleAnimGroupData.cpp stay at 1. So even `<math.h>` precompiled on its own (its C++ overloads are inline)
  holds back the maths units. pchm's earlier runs agree: precompiled.h without matrix.h leaves Matrix.cpp at 8, and
  rwcore.h with rpworld.h leaves it at 10. **Only a precompiled header holding no header at all frees all 17.**
- **The conflict is inside one header's closure.** The 18 `.bss` units need their own class headers precompiled
  (pch2's table). Android's AnimManager.h includes AnimBlendAssocGroup.h, AnimBlendHierarchy.h and Quaternion.h. So
  AnimManager.cpp's `.bss` wants those headers precompiled, and AnimBlendAssocGroup.cpp's and AnimBlendHierarchy.cpp's
  order wants them parsed in the unit. In the same way, Timer.cpp's `.bss` needs Timer.h and credits.cpp's
  Start/Stop doesn't want it (pch2).
- **Code compiled into the `/Yc` object doesn't free the wait.** A header of main's list plus
  `void pchm2_touch_timer() { CTimer::GetTimeInMilliseconds(); }` puts that use in event.obj. credits.cpp still
  comes out Stop, Start (1 out of place), and Timer.cpp and font.cpp are unchanged.

## Decided

- **They weren't a separate project.** Confidence is high.
  - *For one project:* the objects are interleaved, folder by folder and in alphabetical order, with units that need
    the game's header. That's the one project file's order, and neither a library (after every command-line object) nor
    a second project's objects (after the project's own) can give it. The units aren't a subsystem: half a folder,
    one of a class's two files. libGTASA has them in its one game project. Where the `.bss` can tell (font, TxdLoad,
    credits), they were built with `/Yu`.
  - *Against it:* only the function order, and only under cl 13 as build.py runs it: the 17 want no precompiled
    inline, and 59 other units want main's list. That's the same disagreement pch2 found between the order and the
    `.bss` on every class header. The 17 are where it shows up as the order, not the `.bss`.
- **No second project's settings to model.** The only setting that fits all 17 is `/Yu` of a precompiled header with
  nothing in it, not even the CRT's or RenderWare's headers. No real project is set up that way. Modelling it would be
  a per-file setting under another name, and it would describe the emulation, not the original. Even per file, the
  setting would have to be an empty header for these units, and no developer splits AnimBlend*.cpp from AnimManager.cpp
  or PC_PlantsMgr_overlay.cpp from PC_PlantsMgr.cpp that way.
- What's left is pch2's open question: how the original's precompiled header was made or used, such that a precompiled
  class inline (Timer.h's accessors, CMatrix's and CQuaternion's members, AnimBlend*'s) didn't hold its callers in
  these units while the `.bss` still followed `/Yu`. It's one game-wide cause, not a project boundary. Ruled out so
  far: `/YX` (pch2), a creator with code after its headers (tpl, yc), code using the inline in the `/Yc` object (here),
  `/FI` versus the include (pch4).

## Next

- pch2's remaining leads for the mechanism: inline bodies the `/Yc` object emits as COMDATs (an inline the creator
  doesn't only call, but has to emit out of line), and another cl 13 build than 13.00.9466.
- Until then the 40 functions stay counted under "built under an empty precompiled header" in ord8's census, as
  evidence for the mechanism, not for a build change.
- Scratch: scratchpad/pchm2/ (`sweep.py` from ord8, `bss17.py`, `incl.py` include closures, `cmp.py`, the sweeps'
  JSON for main, empty, rw and crt; a `<windows.h>`, CRT and RenderWare header was stopped part way, as many game
  units don't compile under it), backed up to ~/.cache/gtasa-maintainer/pchm2/.
