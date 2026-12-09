# A header-constant block between two files is a file with no code, where Android's file order puts one

Folded into docs/decompiling.md#constants-and-data on 2026-11-15.

Family: data

**Seen:** four initialiser blocks sat between two recorded files' blocks with no file of this binary's `.text` between
those two files, and with nothing of their own in `.rdata` but the header constants. Android's source tree has a file at
each of those places in its file order, and each of those files is a unit with no surviving code, only debug info:

| Block | Between | `.rdata` | Android's file there |
|---|---|---|---|
| `84b0e0` (`MIN_HORIZONTAL_ACCEL` only) | script9.cpp, setpieces.cpp | a lone 0.005 at `85a418`, after the `COMMAND_TASK_...` strings `ProcessCommands1700To1799` (`496e00`) uses and before setpieces.cpp's three | `Control/scriptdebug.cpp` |
| `84b370` (`MIN_HORIZONTAL_ACCEL` only) | stuntjump.cpp, tag.cpp | a lone 0.005 at `85a58c`, after `"Stunt Jumps"` and before tag.cpp's three | `Control/stunts.cpp` |
| `853380` (`MIN_HORIZONTAL_ACCEL` only) | messages.cpp, text.cpp | a lone 0.005 at `870f48`, after messages.cpp's at `870f44` and before text.cpp's three | `Text/pager.cpp` |
| `851500`-`8515a0` (all six) | PedIntelligence.cpp, PedTaskRecord.cpp | 0.005, 3.6, 50 at `86cefc`, after PedIntelligence.cpp's decision-maker strings and before PedTaskRecord.cpp's three | `Peds/PedRoutes.cpp` |

A block of `MIN_HORIZONTAL_ACCEL` alone is a file that includes Camera.h and not handlingMgr.h; all six is both.

Each matched from a file with only the includes (Camera.h, and handlingMgr.h for PedRoutes.cpp), as
`src/Game/Control/scriptdebug.cpp`, `stunts.cpp`, `src/Game/Text/pager.cpp` and `src/Game/Peds/PedRoutes.cpp`.

**And `84ea60`-`84eb00`, accident.cpp's or inifile.cpp's** (the layout fits either), is accident.cpp's by its includes:
Android's accident.cpp reaches Camera.h (through Ped.h, Weapon.h, PedModelInfo.h, ClumpModelInfo.h, BaseModelInfo.h)
and inifile.cpp reaches neither header. Of our files with a recorded block, 210 of 255 reach Camera.h or
handlingMgr.h that way in Android; of those with none recorded, 11 of 90. Our accident.cpp already emitted
`MIN_HORIZONTAL_ACCEL`; with handlingMgr.h included, as Crime.cpp and CutsceneMgr.cpp do, all six match and its
functions are unchanged.

**Doesn't settle:** `854aa0` (VolumetricShadowMgr.cpp or antennas.cpp, both code-less in Android), `84f9a0` (after
NetworkPC.cpp's vtable and strings: netload.cpp or network.cpp), `852440` (TaskCollisionResponse.cpp or
TaskCounter.cpp), `8544d0` (after train.cpp, where Android's Vehicles folder ends).

**Try:** for an unplaced block, list Android's files between the two recorded neighbours' files; one code-less file
there, and no `.rdata` of the block's own past its constants, is the file.
