# 2026-11-23: def, one home for the repeated defines

**Asked** (maintainer): "get rid of all the repeated defines: common defines should be in one place instead of repeated
around the files". On bf09f3f3c, 47 macro names were #defined in more than one src/Game file.

**The inventory** (each name, its files, and whether the bodies agree):

| macro | files | bodies |
| --- | --- | --- |
| DEGTORAD | 37 | 36 `((x) * PI / 180.0f)`; BoneNode.cpp's `(((x) * PI) / 180.0f)` is the same value but not the same bytes (below) |
| RADTODEG | 18 + Maths.h | 18 `((x) * 180.0f / PI)`; Maths.h's was a constant, `(180.0f / PI)`, read by Radar.cpp and PlayerPed.cpp only |
| strcasecmp | 10 | 7 `stricmp`, 3 `_stricmp` (Frontend.cpp, PedIntelligence.cpp, Population.cpp): the same function, but not the same link (below) |
| HUD_X, HUD_Y | 4 | identical (Radar.cpp's parameter is `v`, the others' `a`) |
| SCREEN_SCALE_X | 2 | identical; the same value as HUD_X, with a `(float)` cast |
| ENVMAPPIPEDATAPTRPTR, ENVMAPPIPEDATAPTR | 3 | identical |
| D3D* stand-ins (31 names) | 2 or 3 | identical, the SDK's values; Main.cpp and osw.cpp share D3DSGR_CALIBRATE |
| TRUE | 2 | identical (jpeglib.h, win/event.cpp) |
| REPLAY_MODE_PLAYBACK | 2 | identical (replay.h, streaming.cpp) |
| MI_GANG_SMOKE, MI_GANG_DRINK | 2 | identical |
| LINE_IS_EMPTY_OR_COMMENT | 2 | identical |
| FX_DIV256 | 2 | identical |
| CDSTREAM_STATUS_READING, _QUEUED | 2 | identical |
| CLAMP | 2 | different: Camera.cpp's `x < lo ? lo : (x > hi ? hi : x)`, Transmission.cpp's min-then-max (Android's two files differ too) |

**Learned:**
- **A macro's brackets are bytes.** BoneNode.cpp's `(((x) * PI) / 180.0f)` is Maths.h's DEGTORAD with a pair of
  brackets round the product; with Maths.h's body EulerToQuat (6171f0) differs in 258 bytes. cl 13 keeps a bracketed
  float subexpression as a node of its own in the scheduler (the same thing the files' comments say of DEGTORAD's outer
  brackets). Android's BoneNode.cpp has a DEGTORAD of its own too, with yet another body, so it stays local, after an
  `#undef`.
- **stricmp and _stricmp aren't one value.** They're one function, but the old name comes through OLDNAMES and the new
  one straight from LIBCMT, which decides where the linker pulls stricmp.obj (#3752: everything before AnimManager.cpp,
  the original's first direct reference, calls the old name).

**Done (this PR, DEGTORAD and RADTODEG):** both are in Maths.h, next to PI, with Android's bodies (the ones its
Camera.cpp, Ped.cpp, PedIK.cpp, TaskAttack.cpp, TaskJumpFall.cpp and watercannon.cpp define; Android has no shared home
for them, and libGTASA's DWARF has no macros: its .debug_macinfo is empty). The 36 identical copies and the eleven
`#undef RADTODEG` are gone; each file keeps its libGTASA rows in a comment that names Maths.h's macro. Maths.h's old
constant RADTODEG, `(180.0f / PI)`, was ours, and its two readers (Radar.cpp's DrawRadarMap horizon, PlayerPed.cpp's
EvaluateTarget) now have its expansion written out, the same tokens. BoneNode.cpp keeps its own after an `#undef`. No
include changed: every file that converted already read Maths.h. Same bytes, every gate.

**Decided:** one PR per family or two, each with its own journal entry (so they don't conflict): strcasecmp next, then
HUD_X/HUD_Y with SCREEN_SCALE_X/Y, then the pipelines' ENVMAPPIPEDATAPTR and D3D stand-ins, then the small pairs.
