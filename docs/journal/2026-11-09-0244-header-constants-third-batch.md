# 2026-11-09: the shared header constants' initialisers, the blocks from 84fc20

**Done:** after #1177's pilot, the header-constant blocks whose first initialiser is at or above `84fc20` (#383's tail and
#384), in three batches of about 17 files. Each block was placed in a file from the data its own object defines (its
`config/aliases` rows) on both sides of the block's `.bss`, or on one side there and right after its constants in
`.rdata`, or from the next initialisers in `.text$yc` building the file's globals; then the file got `Camera.h` (and
`handlingMgr.h` for the five) where its includes didn't reach them, and its initialisers were accepted by key. Every
block that compiled matched at once; the only fallout was WaterLevel.cpp's `HandleBeachToysStuff` guard word going from
`$S5` to `$S15` (guards2.py from the pilot fixed the row).

**Learned:** a file's `0.005f` (and `3.6f`/`50.0f`) are the first non-COMDAT `.rdata` it has, so the `.rdata` after a
block's constants names its file where the `.bss` sits on a boundary between two files
(docs/symptoms/2026-11-09-0244-a-files-header-constants-start-its-rdata.md). One block per file settles the rest of such
cases: a block between file A's data and file B's, where B's block is known, is A's. Several files that don't include
`Camera.h` in `src/` have the block (2dEffect, PCSave, text, MemoryMgr, font, the weapon files), so the original's
include lists were longer than ours.

**Next:** the blocks left are in files not in `src/` yet (TaskJumpFall, the task files between TaskCarUtils and cover,
Init/AudioEngineInit overlays) or in runs of small files with no data of their own (CivilianPed, CopPed, DummyPed,
EmergencyPed, Gangs between PC_PlantsMgr and Ped; CutsceneObject, cutscenecamera, ColAccel), where only link order
places them. A unit's text order in functions.csv follows link order closely enough to propose those, but the data
doesn't prove them.
