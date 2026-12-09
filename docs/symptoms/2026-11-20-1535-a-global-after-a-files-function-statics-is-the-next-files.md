# A global after a file's function statics is the next file's

Family: data

**Symptom:** a file's `.bss` would be in the original's order but for one global. The original has that global after
the file's function statics, which no plain or zero-initialised definition in the file can give (PC_PlantsMgr.cpp's
`tex_gras07Si` at c09174, after CalculateWindBending's and Update's statics at c09168-c09171).

**Try:** the next file's own section. The linker lays out one object's `.bss` and then its function statics' COMDATs
before the next object's, so a global just past them is the first of the next file's `.bss`, and the functions that
use it may be that file's too. PC_PlantsMgr_overlay.cpp's `.bss` starts at c09174 with `tex_gras07Si` (its one plain
global, then Camera.h's constant at c09178). CPlantMgr::Initialise, which writes it, is at 5dd910, after the overlay's
ReloadConfig, and the static helpers it calls with registers (ReadGrassClump to loadGrassModelSet, 5dd040-5dd370)
are just ahead of the overlay's first function. All of them in PC_PlantsMgr_overlay.cpp compile to the same bytes,
and both files' `.bss` are then the original's. This corrects decompiling.md's row on `loadGrassModelSet_`, which
took the two files for one object (dat8, 2026-11-20).
