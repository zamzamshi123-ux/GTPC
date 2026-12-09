# 2026-11-23: #3750 (ovl) the `_overlay` and `_overlap` files against the PC layout

**Asked:** inc's lead: for each of the ten `_overlay`/`_overlap` files (Android's names), decide from the PC exe with
inl3's slot method whether its functions were part of the main unit (whose IL would then come ahead of that unit's
held-back functions), their own unit under another name, or right as they are; merge, rename or leave accordingly.

**Method** (scratch scripts in scratchpad/ovl, lost on reboot): `runs.py` lists each unit's runs of code from
config/functions.csv by address; `druns.py` the same for config/data/ by section (`.rdata`, `.xdata$x`, `.data`, `.bss`)
with each run's neighbours; `order.py` takes each game unit's longest run as its object's place and checks consecutive
names in plain ASCII and in case-insensitive order. Against libGTASA's config/units.csv (link order, code ranges and
code-less units).

**Found** ([symptom](../symptoms/2026-11-23-0232-the-overlay-files-are-their-own-objects-in-androids-overlay-group-not-in-their-main-units-run.md)):
every one of them is its own object. Their code, data, EH tables and `.text$yc` initialisers all lie in one group between
Clothes/ and Pipes/ (5a8660-5d5970 in `.text`, 867218-86bb1c in `.rdata`), in libGTASA's link order for the same files
(its units 510-520, 570-571). The main units (CutsceneMgr.cpp, FileLoader.cpp, AudioEngine.cpp, GenericGameStorage.cpp,
credits.cpp, InteriorManager.cpp) have their code and data in their own folders' runs, so LINK couldn't have made one
object of both. PC_PlantsMgr_overlay sorts right after PC_PlantsMgr.cpp anyway, but has its own Camera.h constant and
initialiser and its own `.bss`. AnimManagerData_overlay has no code, and its `.rdata` (869b78, the animation names) is
at libGTASA's place for it, between FileLoader_overlay and AudioEngineInit_overlay. The eight functions of these files
found outside the group are inline copies among other objects' copies (kind 2), and `CPools::Save`/`Load` at 5d0880 are
Pools.h inlines GenericGameStorage_overlap emits first.

| file | outcome |
|-|-|
| credits_overlay.cpp | left: own object at the head of the cutscene group; credits.cpp (Start, Stop) is in Renderer/ |
| CutsceneMgr_overlay.cpp | left: own object; CutsceneMgr.cpp is at 4d5970 in Animation/ |
| FileLoader_overlay.cpp | left: own object; FileLoader.cpp is at 536e90 in Core/ |
| AnimManagerData_overlay.cpp | left: code-less, its `.rdata` in libGTASA's slot |
| AudioEngineInit_overlay.cpp | left: own object; AudioEngine.cpp is at 506cc0 in Audio/ |
| Init_overlay.cpp | left: own object, no main unit |
| InteriorInit_overlay.cpp | left: own object; InteriorManager.cpp is at 597fe0 in Interiors/ |
| GenericGameStorage_overlap.cpp | left: own object; GenericGameStorage.cpp is at 618cf0 in SaveLoad/ |
| savegame_overlay.cpp | left: own object, after GenericGameStorage_overlap as in libGTASA |
| PC_PlantsMgr_overlay.cpp | left: own object after PC_PlantsMgr.cpp (two Camera.h constant copies, two initialiser sets) |

Nothing was renamed: within the group's sub-folders every name sorts in plain ASCII as Android has it, except
`credits_overlay` ahead of `CutsceneMgr_overlay`, which only says it was in a group of its own or spelled with a capital,
and changing case isn't backed.

**Counts** (`link7.py --compare` on a1c948765, nothing changed): 843 of 11810 functions out of place in 147 of 470
objects; COMDATs from another object 7 of 16173; `.text` objects laid out as the original's 659 of 880; by input section
group `.rdata` 269 of 336, `.data` 216 of 218, `.bss` 239 of 241. `reorder.py --dry-run --quick` on the nine files with
code: 38 of 253 out of place (savegame_overlay.cpp 27 of 77, AudioEngineInit_overlay.cpp 4, FileLoader_overlay.cpp,
Init_overlay.cpp and PC_PlantsMgr_overlay.cpp 2 each, CutsceneMgr_overlay.cpp 1), no better order; the full search (600 s) on savegame_overlay.cpp and AudioEngineInit_overlay.cpp finds none either.

**Learned:** the object order is plain ASCII within a folder (decompiling.md's rule already says so; inl3's symptom says
case-insensitive, which its own slot doesn't distinguish): 33 breaks against 49, and every ASCII break is a folder's edge
but three. Those three are leads for PC names: `AudioFileQT.cpp` sorts where an `AEQ...` name would (between
AEPoliceScannerAudioEntity and AERadioTrackManager), `UserTracks.cpp` where AEUserRadioTrackManager would (known), and
`osw.cpp` comes after `protCheck.cpp` in win/. And libGTASA's own group order is the same groups sorted without case.

**Left:** inc's other lead (which inline bodies the original's headers had elsewhere) is what's left for the held-back
functions; the overlay files hold none of the missing IL. savegame_overlay.cpp's 27 out of place are the largest count
in the group, not looked at.
