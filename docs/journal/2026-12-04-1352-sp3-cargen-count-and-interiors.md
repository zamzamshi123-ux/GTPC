# 2026-12-04: car generators count down a fixed number of cars, and interior ones are drawn (GTA_FIXES, from SilentPatch, sp3, #5007)

**Done.** Two of SilentPatch's fixes in `CCarGenerator::DoInternalProcessing` (cargen.cpp), rewritten as plain source
under `GTA_FIXES` (SilentPatch for GTA SA, MIT, by Silent, used with his permission): "car generator counters now work
properly for generators with a fixed number of spawns" (SilentPatch credits that one to spaceeinstein) and "car
generators placed in interiors are now placed correctly".

**Cause, in our source.**
- *The count.* `SWITCH_CAR_GENERATOR` with a count of 1 to 100 calls `GenerateNumber`, which stores the count in
  `GenerateCount`; 0xffff (`CARGEN_GENERATE_FOREVER`) is the endless generator. After a car is made, PC has
  `if (GenerateCount < -1) GenerateCount--;`, but `GenerateCount` is a `UInt16`, so the test compares 0..65535 with -1
  and never holds: a generator told to make N cars made them forever. The original's bytes are the same
  (`movzx ecx, ax` / `cmp ecx, -1` / `jge` at 6f3e2c), which SilentPatch turns into `movsx` and `jz`: count down unless
  the count is the endless one.
- *Interiors.* The interiors are built above the map (`WORLD_INTERIOR_MIN_Z`, 950, and up), and an entity is drawn
  only in its own area or in `AREA_CODE_ALL`. A generator's new vehicle keeps area 0, the outside world's, so the two
  generators in Madd Dogg's mansion (a quad and a kart, area 5) made cars that were never seen. SilentPatch replaces
  the `SetPosition` call at 6f3b30 with one that also puts a vehicle at 950 or higher in area 13 (`AREA_CODE_ALL`).

**The change.** Under `#if defined(GTA_FIXES)`: `if (GenerateCount != CARGEN_GENERATE_FOREVER) GenerateCount--;`, and
after the vehicle's `SetPosition`, `SetAreaCode(AREA_CODE_ALL)` when its z is `WORLD_INTERIOR_MIN_Z` or more.

**Checked** with a headless probe (the Linux port with the side-by-side scene hook, built with `GTASA_FIXES` on and
off, the probe code only in a scratch tree):
- a generator made at Grove Street, `GenerateNumber(2)`, one car made with `DoInternalProcessing`: `GenerateCount` 2 -> 2
  without the fix, 2 -> 1 with it;
- the scene in Madd Dogg's mansion (area 5) finds the two generators above 950 (1279.2 -829.6 1084.8, model 471, and
  1269.9 -835.0 1084.8, model 571); the first one's car comes out in area 0 without the fix, area 13 with it.
Not checked: a fixed-count generator running out in play, and the mansion's cars on screen.

**Next.** #5007's list.
