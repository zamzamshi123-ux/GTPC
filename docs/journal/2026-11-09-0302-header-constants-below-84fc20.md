# 2026-11-09: the header constants' initialisers below 84fc20, 39 more files

**Done:** after #1177's pilot, the `MIN_HORIZONTAL_ACCEL` block (and handlingMgr.h's five where present) of 39 more
files with `k1 < 84fc20`: 198 initialisers accepted by key. Units were taken only when their own data (their `config/aliases`
rows, or data that only their asm functions use) sits on both sides of the block's `.bss`, or when the initialisers right
after the block build their globals (TempColModels.cpp's col models, script.cpp's `CTheScripts` arrays, `g_fxMan`,
`AESoundManager`, `g_LoadMonitor`, `gMatrixList`, `g_interiorMan`...). 16 files gained `Camera.h` and/or `handlingMgr.h`
includes, placed so `MIN_HORIZONTAL_ACCEL` comes first as in the original (AEPoliceScannerAudioEntity.cpp is the one
file below 84fc20 with the five first, `84ca90`-`84cb30`, and its includes already give that order). zones.cpp's guard row
moved from `$S1` to `$S3`. `build.py` matched throughout, 4c27d4 included.

**Learned:** AEVehicleAudioEntity.cpp's `MIN_HORIZONTAL_ACCEL` (`84cd70`) can't be accepted, as try-func's data check reads
the padding after its 0.005f (docs/symptoms/2026-11-09-0302-data-check-reads-padding-after-a-constant.md). Link order for
`.text$yc`, `.bss` and `.text` is the same, so a block between unit A's last data and unit B's first is A's, B's or a file
between them; when A and B both have their block elsewhere (`849ec0`, `84a0a0`, `84c600`, `84d330`/`84d350`), it's a file
with no data of its own around it, which needs other evidence.

**Next:** besides Camera.cpp's (another agent's) and conversations.cpp's (open PR #980), the 87 blocks left below 84fc20 have no such evidence: runs of identical blocks with no data of their own
(`84a7e0`-`84b0e0` among the script files, `84b670`-`84b970`, `84f380`-`84f5c0`), files not in `src/` yet, or a gap
between two units. Link order (alphabetical within a folder, e.g. `script10`..`script13`, `script2`..`script9`) could
place most of them once more files are in `src/`.
