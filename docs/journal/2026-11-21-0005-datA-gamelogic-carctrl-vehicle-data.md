# 2026-11-21: datA, gamelogic.cpp's and carctrl.cpp's `.bss` and Vehicle.cpp's `.rdata`, with their count windows paid (#2746)

**Done:** three sections that dat9 left as "not attempted" (count-fragile) are the original's and placed:

| file | range | how |
|-|-|-|
| gamelogic.cpp | `.bss` 96a840-96ab24 | Android's definitions in its order, `= 0` on four, Android's three missing members |
| carctrl.cpp | `.bss` 969070-9690e8 | Android's definitions in its order, `= 0` on the CCarCtrl statics, four of Android's |
| Vehicle.cpp | `.rdata` 871d88-871e30 | its 39 constants in the original's definition order, one block |

data-rows.py isn't one of the tools our wrapper runs, so the rows, the labels and the asm cuts are by hand, as it
writes them: a `config/data/` row per section, a `config/labels/` row for each of the asm's labels inside it on
`__placed_d<address>`, the asm file removed and its `config/link.txt` entry kept (each section was a whole asm file).

**gamelogic.cpp.** The original's layout is Android's definitions (its gamelogic.cpp:63-90) as the precompiled header
lays them out:
- the plain ones last defined first, `f2PlayerStartHeading` (96a840) to `ActivePlayers` (96a8b1). The 12 bytes after
  `f2PlayerStartHeading` that nothing on PC reads are Android's `MissionDropOffReadyToBeUsed` (96a844) and
  `ShortCutDropOffOrientationForMission` (96a848), and `AfterDeathStartPointOrientations` is 8-aligned at 96a850;
- `bPlayersCannotTargetEachother`, `bPlayersCanBeInSeparateCars`, `nPrintFocusHelpTimer` and `nPrintFocusHelpCounter`
  (96a8b2-96a8bb) in definition order after them: zero initialisers (class K, #3296);
- the six header constants, then the constructed ones in definition order: `SkipDestination`,
  `AfterDeathStartPoints[16]`, Android's `ShortCutDropOffForMission` (96a9a0, the last 12 of what IDA called
  `AfterDeathStartPoints`), `vec2PlayerStartLocation`, `SavedWeaponSlots`.

The three members (libGTASA's gamelogic.h:63-65) cost gamelogic.h's six count-fragile readers 3 symbols: Camera.cpp's
518500 and 51a740 and carctrl.cpp's 430050, 4341c0 and 435830 broke (dat3 saw 51b850). Camera's window is now -8..0
(after #3617), so it can't take +3. gamelogic.h's #3499 payment `FindNearestLegalDirection(CPlayerPed *, float)`
(DWARF-only, no caller) costs exactly 3; it goes, as dat7's PostEffects.h payments did, and every reader is where it
was.

**carctrl.cpp.** Android's definitions (its carctrl.cpp:79-107): the file's plain globals last defined first
(`bSequenceOtherWay` at 969070 to `apCarsToKeep` at 969084), then `gpTestCar`, `gpPhysicsCar` and the CCarCtrl statics
in definition order (96908c-9690cf), which needs a zero initialiser on each (class K), then the header constants
(9690d0-9690e7). New: Android's `gpTestCar` and `gpPhysicsCar` (libGTASA's carctrl.cpp:84-85), its `MiamiViceCycle` and
`LastTimeMiamiViceGenerated` (9690c4, 9690c8; carctrl.h:146-147 (at c63194c7a) in the DWARF), unread on PC, and
`bCarIsBeingCreated` (9690cc, declared already, defined only in asm). The cheat.cpp items data-map.md gave to carctrl
(96914f, 96915b, 969176, 96917a) are inside cheat.cpp's `m_aCheatsActive` run, not carctrl's.

The header's +2 and the file's +2 put carctrl.cpp at +4, where its three fragile functions differ (they differ at +3,
+4, +14, +15 and +19 from main, and match from -13 to +2 and +5 to +13). Init_overlay.cpp's 5bd830 and train.cpp's
6f8170 match from -10 to +14. libGTASA's DWARF-only `CountCarsOfType(Int32)` (carctrl.h:172, no libGTASA unit defines
it) adds 2 more, a #3499 payment like the header's other two: carctrl.cpp is at +6, the other two at +4.

**Vehicle.cpp.** The original's `.rdata` has the same 42 floats as ours in another order: after the header constants,
`VEHICLE_BILLS_EXTENSION_LIMIT` (871d94), `PLANE_STALL_ANGLE`, the eight `ROTOR_*`, the seaplane's tweaks with
`BOAT_COLLISION_TURFORCEMULT`, `fSeaPlaneWaterResistance`, the four splash constants, the four `TOW_*`, the ten
`s_*AutoAimAngle` and the two `HEADLIGHT_ZR350_*`. cl writes a file's constants in definition order (tried: the block
moved to the top gives exactly that order). That order is Android's order of the functions that read them
(FlyingControl 2294, BladeColSectorList 2946, ProcessBoatControl 3243, ApplyBoatWaterResistance 3583, DoBoatSplashes
3628, UpdateTrailerLink 5351, UpdateTractorLink 5401, GetPlaneGunsAutoAimAngle 5591, DoVehicleLights 6791), all but
`VEHICLE_BILLS_EXTENSION_LIMIT` (AddSingleWheelParticles, 4227), which the original has first. Our file keeps the exe's
function order, where GetPlaneGunsAutoAimAngle comes before all the others, so the constants are one block at the top.
Every function still matches. Vehicle.h doesn't change, so no other unit moves.

**Also in carctrl.cpp: #2518's pad in SteerAIHeliTowardsTargetCoors (42a630) is gone.** crK's lead (#2518): libGTASA's
member-load columns put every access through `pHeli->` (11349:13, 11351:78, 11356:78/103, 11357:64/89, 11358:43/68),
one column further on than Android's `pVeh->`. Read through the cast local, the distance's x term comes out as the
original's, so the unused `nUnused` goes. It adds no symbol, and 430050's group still matches.

**Gates:** see the pull request. data-coverage.py on 1ce02db95 before and after: `.bss` 0x6e90 bytes in 28 files to
0x6b34 in 26, `.rdata` 0x14ea in 63 to 0x1442 in 62, `.data` unchanged.
