# A loop bound's column gives its length, not its name, so pin the header's spacing from the `<` row first

Family: loops

**Symptom:** a `for` header's `++` row in libGTASA sits k columns right of ours, where our bound is a number (`i < 8`),
so the bound looks like a name k characters longer. Or ours is a name and the row wants a shorter spelling. Reading k
off the `++` column alone assumes the original was spaced as ours is.

**Try:** fix the row's spacing from its own earlier columns before reading a length from a later one. In a header the
`<` row does it: a tight `for(i=0;i<` puts `<` at the `for`'s column + 9, the spaced `for (i = 0; i < ` at + 14. Then
the `++` column gives the bound's length. fin (#3838) read `CTaskAllocatorKillThreatsDriveby::AllocateTasks`' `i++` at
column 51 with our spacing and got a 29-character bound. No 29-character name of value 8 exists, in the DWARF or in
Android. unr (#3848) checked the `<` rows: `CTaskAllocatorKillThreatsBasic::ComputeClosestPeds` has 739 [4 13 52] and 761
[3 12 51], `<` at the `for` + 9, so the header was tight and the bound has 36 characters:
`CPedGroupMembership::MAX_NUM_MEMBERS`, which Android writes in 29 such loops. unr landed it in nine loops of four
functions, same bytes (taskallocator.cpp:358, 373, 416, 630, 656 among them). A loop with no `++` or `<` row
(unrolled) says nothing, and keeps its `8`.

The same holds for any expression. Work the tight model out on the whole line, since a blank before an operator
belongs to the next segment (cnm, #3858). `Interior_c::PlaceObject` (5934e0) had `rot * 3.1415927f / 180.0f`. Row 1135
is [10 21 24]: `RotateZ` at 10, the `*` 11 after it, which is the tight `RotateZ(rot*`, and the `/` 3 after that, so the
name between them has 2 characters. `PI` is the only name of that value and length (Maths.h's define), and `rot * PI /
180.0f` (Interior.cpp:781) kept the bytes. In `CMessages::Display` row 228 is [3 41 78] against ours [9 47 65]: the `<`
at our offset (the depth's 6), the `++` 19 further right, which is `NUM_BIG_MESSAGE_ROWS` (a DWARF enumerator, Android's
text at every site) against our `7`. That one is backed but blocked: the enumerator in messages.h moves ControllerConfig's
52fe10 by +1, and its room is 0..0 (patch in `~/.cache/gtasa-pc/enum/cnm/num-big-message-rows.patch`).

Most loop-bound steps have no backed name. A bound is usually a `#define`, which the DWARF doesn't keep, so the column
gives a length and nothing names it. cnm's sweep (`~/.cache/gtasa-pc/enum/cnm/`, over cov's tables) left these as
leads, each with the length its `<` row pins: CFireManager::Update's `C < 60` 9 characters, AddPermanentShadow's `< 48`
25, CTheCarGenerators::Save's `< 500` 18, CRopes::Shutdown 11, CSkidmarks::RegisterOne 16, ProjectileInfo 20,
conversations 26, CGarages::Update 15, pedpath 11, script11 20 (twice), StreamZoneModels_Gangs 12, Frontend_PC's
UserInput 28, PlayLoadedDialogue 25, CreateDeadPedWeaponPickups 20. The other way round, some of our names are too long
for their rows, so the real name is another, unknown one: pathfind.cpp's `PATH_MAP_HALF_WIDTH` (19, the rows want 15),
`NUM_PATH_MAP_AREA_X`/`_Y` (16) and `NUM_PATH_MAP_AREAS` (15), clouds.cpp's `NUM_MOVING_FOG` (6) and
`NUM_VOLUMETRIC_CLOUDS` (16), watercannon.cpp's `NUM_WATERCANNON_POINTS` (19) and `AE_AIRCRAFT_FRONT_TO_REAR_LEAKAGE`
(13, five functions). A name that only has the right length isn't evidence; it is #3299's marked invention at best.

**A step that looks like a shorter name can be swapped operands (lds15, #3870).** Check every column of the row
against the other operand's length before reading a name's length off it. `AE_AIRCRAFT_FRONT_TO_REAR_LEAKAGE`, listed
above as too long, isn't. In `CAEVehicleAudioEntity::ProcessPlayerProp` libGTASA's row 6359 is [29 45 82]: the `-` at
29, the multiply at 45 and the multiply by the volume at 82. That is 13 characters from the `-` to the
first `*`, which is `xy_normalised`, and 33 from there to the last `*`, which is the DWARF variable
(`_ZL33AE_AIRCRAFT_FRONT_TO_REAR_LEAKAGE`, declared at 5769). So the original wrote `(1.0f - xy_normalised *
AE_AIRCRAFT_FRONT_TO_REAR_LEAKAGE)`, and cnm's 13-character name was the other operand. lds15 swapped the operands in
the five functions (AEVehicleAudioEntity.cpp:4747, 4994, 5294, 5411, 5878), same bytes. The other names above stay
leads: pathfind's have steady lengths but no backed spelling, and clouds' and watercannon's rows disagree with each
other.

`NUM_BIG_MESSAGE_ROWS` isn't blocked any more. dod2 (#3862) landed it with its combination of DWARF-only declarations
([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md)).
