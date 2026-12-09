# 2026-12-04: Skimmer gets wheel values when its vehicles.ide line has none (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed Skimmer not spawning correctly (and shooting up the sky) on Windows 11 24H2"
(SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CFileLoader::LoadVehicleObject` (FileLoader_overlay.cpp).

**Cause, in our source.** `LoadVehicleObject` reads a `vehicles.ide` line with one `sscanf` into locals; `wheelClass`
starts at -1, but `wheelId`, `wheelScale` and `wheelScaleRear` aren't initialised (the original has no stores for
them, #3296). Skimmer's line (`460, skimmer, ..., plane, ..., 5, 0, 0`) ends before them, like the boats', and the
"plane" branch hands them to `SetWheels` anyway: whatever the stack held. The vehicles load one after another from the
same caller, so as long as nothing between two calls touched that stack, Skimmer got the line before's (topfun's -1,
0.7, 0.7) and nobody noticed; where the file reading uses more stack (Windows 11 24H2's `fgets`), it gets garbage: a
wheel model that isn't one, wheel scales in the trillions.

**The change.** Under `#if defined(GTA_FIXES)`: the three start as -1, 0.7 and 0.7, SilentPatch's values (and
topfun's, which Skimmer has always had in practice). Lines that have the values are read as before.

**Checked** headless under wine, with `scene-hook.patch` and a scratch probe (not committed) in the
`build.py --nonmatching` exe, with and without `--fixes`. The probe fills 2 KB of stack with 0x55 before every
`vehicles.ide` line (a function in another unit, called from `LoadObjectTypes` just before `LoadVehicleObject`),
standing in for the new system's file reading, and once the scene is ready prints the wheel values of models 459-461:

| model | PC | `--fixes` |
| --- | --- | --- |
| 459 topfun | -1, 0.7, 0.7 | the same |
| 460 Skimmer | 21845 (0x5555), 1.47e13, 1.47e13 | -1, 0.7, 0.7 |
| 461 pcj600 | -1, 0.67, 0.67 | the same |

Skimmer's spawn itself wasn't watched.

**Next.** #5007's list.
