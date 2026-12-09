# The `_overlay` files are their own objects, in Android's overlay group, not in their main unit's run

Family: tools

**Symptom:** a file named after Android's PS2-overlay split (`FileLoader_overlay.cpp`, `CutsceneMgr_overlay.cpp`,
`Init_overlay.cpp`, `savegame_overlay.cpp`...) looks like it might have been part of its main unit on PC
(`FileLoader.cpp`, `CutsceneMgr.cpp`), whose IL would then come ahead of that unit's held-back functions
(docs/symptoms/2026-11-23-0530-*). It wasn't, for any of the ten (ovl, #3750, on a1c948765). Each object's code, `.rdata`,
`.data`, `.bss`, EH tables (`.xdata$x`) and `.text$yc` initialisers are one run each, and all six sections put them in one
sequence that is libGTASA's link order for the same files (its units 510-520 and 570-571), not in the main unit's
folder:

| object | code | `.rdata` | `.text$yc` | main unit's code and data |
|-|-|-|-|-|
| credits_overlay | 5a8660 | 867218 | 84ff60 | credits.cpp 7170e0 (Renderer), `.bss` c6e978 between clouds and fluff |
| CutsceneMgr_overlay | 5af900 | 8684e0 | 84ff80 | CutsceneMgr.cpp 4d5970 (Animation), `.data` 8a461c after AnimManager |
| (CutsceneObject, cutscenecamera, ColAccel) | 5b1980-5b2aa0 | | 850060-850140 | |
| FileLoader_overlay | 5b3240 | 868b34 | 850200 | FileLoader.cpp 536e90 (Core), `.rdata` 8639a4 after EntryInfoList |
| AnimManagerData_overlay (no code) | | 869b78 | | AnimManagerData.cpp 4d56f0 |
| AudioEngineInit_overlay | 5b9330 | 86a410 | 8502c0 | AudioEngine.cpp 506cc0, `.rdata` 862e48 before audiozones |
| Init_overlay | 5b9e40 | 86a45c | 850380 | (no Init.cpp) |
| InteriorInit_overlay | 5bfb40 | 86ab88 | 850480 | InteriorManager.cpp 597fe0 (Interiors) |
| (fxLoad, libjpeg, jpeg.cpp) | 5c05f0-5d0820 | | 850540-850560 | |
| GenericGameStorage_overlap | 5d08a0 | 86b964 | 850620 | GenericGameStorage.cpp 618cf0, `.rdata` 86d2cc before PCSave |
| savegame_overlay | 5d1b70 | 86bb08 | 8506e0 | |
| PC_PlantsMgr_overlay | 5dd040 | 86bf24 | 8509a0 | PC_PlantsMgr.cpp 5db260, the object before it |

LINK puts an object's code in one run, so a function of the main unit can't sit 400 KB away from the rest of it. The
eight functions of these files that do lie elsewhere (`CEntity::GetModelIndex` at 404420, `CMaths::Pow` at 470000,
`CBoundBox`'s constructor at 470100...) are inline copies among other objects' copies, which is kind 2 (which object has a
copy), not a misfiled unit. `CPools::Save` and `Load` at 5d0880, ahead of GenericGameStorage_overlap's functions, are
Pools.h's inlines, which that object emits first. PC_PlantsMgr_overlay sorts right after PC_PlantsMgr.cpp either way, but
it has its own Camera.h initialiser (8509a0, after PC_PlantsMgr.cpp's 8508f0-850970), its own copy of Camera.h's
`MAX_HORIZ_MOUSE_ACCEL` in `.rdata` (86bf24, PC_PlantsMgr.cpp's is 86bf10) and its own `.bss` (c09174, after
PC_PlantsMgr.cpp's), and a header constant gives one copy per object, so it's two objects too, as are
GenericGameStorage_overlap and savegame_overlay (a Camera.h set each, 850620-8506c0 and 8506e0-850780). Of the 9 files
with code, `reorder.py --dry-run --quick` finds 38 of 253 functions out of place (27 of them savegame_overlay.cpp's 77),
with no better order.

The group's order is libGTASA's, read as sub-folders in plain ASCII order (capitals before lowercase, decompiling.md's
rule; inl3's symptom says case-insensitive, but its AEPCBankLoader slot holds either way): `ClothesBuilder`, `OctTree`,
`clothes`; `credits_overlay`; `CutsceneMgr_overlay`, `CutsceneObject`, `cutscenecamera`; `ColAccel`,
`FileLoader_overlay`; `AnimManagerData_overlay`, `AudioEngineInit_overlay`, `Init_overlay`, `InteriorInit_overlay`,
`fxLoad`; ...; `GenericGameStorage_overlap`, `savegame_overlay`. libGTASA's are the same groups sorted without case
(`credits_overlay`, `cutscenecamera`, `CutsceneMgr_overlay`, `CutsceneObject`; `fxLoad` between `AudioEngineInit` and
`Init`). Only `credits_overlay` ahead of `CutsceneMgr_overlay` doesn't sort in ASCII, so it was a group of its own or
spelled with a capital.

Across the game's objects, plain ASCII order has 33 breaks and case-insensitive order 49. Every ASCII break is at a folder's
edge, but for three: `AudioFileQT.cpp` between `AEPoliceScannerAudioEntity` and `AERadioTrackManager` (an `AEQ...` name
would sort there), `UserTracks.cpp` where `AEUserRadioTrackManager` would sort (known), and `osw.cpp` after `protCheck.cpp`
in win/ (a name after `p` would sort there).

**Try:** leave the `_overlay` files as they are: merging one into its main unit would make one object of two that the
original has in different places, and no IL would come from it. A held-back function's missing IL isn't in these files.
Before moving a function between files, check its object's run in all of `.text`, `.rdata`, `.data`, `.bss`, `.xdata$x`
and `.text$yc`, and compare the folder order in plain ASCII, not case-insensitive.
