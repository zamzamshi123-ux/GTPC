# cl writes a file's own `.rdata` constants in definition order, so define them as one block in the original's order

Family: data

**Symptom:** a file's own `static const float`s are all there with the right values, but its `.rdata` run (still an
asm placeholder) has them in another order, and the file keeps the exe's function order, so defining each constant
next to the function that reads it gives no useful order. Vehicle.cpp's 871d88-871e30: ours had the auto-aim angles
first, then the seaplane's, then the headlight, the stall angle, the rotor and tow constants.

**Try:** sort them by the addresses the original reads them from and define them as one block at the top of the file,
after the includes, in that order; cl 13 writes them in definition order after the header constants. datA (#3640) did
this for Vehicle.cpp's 39 constants and placed the run (the asm file went, same bytes everywhere):

```cpp
// The file's own .rdata (871d88-871e30): its constants in the order the original defines them, after the header
// constants (MAX_HORIZ_MOUSE_ACCEL, HEADER_CONST_3_6, HEADER_CONST_50). ...
static const float VEHICLE_BILLS_EXTENSION_LIMIT = 1.0f;
static const float PLANE_STALL_ANGLE = 20.0f * PI / 180.0f;  // PC's (871d98): Android's is 42 degrees
static const float ROTOR_TURN_SPEED = 0.2f;
...
static const float HEADLIGHT_ZR350_ANGLE = 40.0f * PI / 180.0f;
static const float HEADLIGHT_ZR350_RATE = 0.01f;
```

The order turned out to be mostly Android's order of the functions that read them (FlyingControl,
BladeColSectorList, ProcessBoatControl, ApplyBoatWaterResistance, DoBoatSplashes, UpdateTrailerLink,
UpdateTractorLink, GetPlaneGunsAutoAimAngle, DoVehicleLights), with the PC-only `VEHICLE_BILLS_EXTENSION_LIMIT`
(871d94) first, so where Android's functions are known the order can be read off them and checked against the
addresses.

**No `extern` needed (wcf, in #3645):** watercannon.cpp declared its 14 constants `extern "C" const float` with the
asm holding the values, and Stats.cpp declares its TweakFloats `extern const float` at the top and defines them as
external `const float`s, so that cl reads them from the file's data instead of folding them. Neither is needed for that.
Defined as libGTASA's DWARF has them, file-level statics (parent the compile unit, no `DW_AT_external`) right before
the functions that read them, cl 13 still writes them as the file's own named `.rdata` in definition order, not as
`__real@` constants, and the reads stay loads. watercannon.cpp's 872a28-872a5c came out the same, with its 14 alias
rows gone and no tag:

```cpp
// libGTASA's DWARF: two TweakFloats of this file (no DW_AT_external), declared at 326-327, right before PushPeds (330)
static TweakFloat WATER_CANNON_SPEED_FRACTION = 0.1f;
static TweakFloat WATER_CANNON_PUSH_FRACTION = 0.1f;
...
// libGTASA's DWARF: twelve TweakFloats of this file, declared at 530-545 in groups of 3, 3, 2, 2, 2, right before
// FireTruckControl (551), ...
static TweakFloat PLAYER_FIRETRUCK_ELEVATION_MAX = DEGTORAD(20.0f);
```

(`TweakFloat` is Entity.h's `typedef const float`.) Two blocks defined apart still form one run, as their readers come
in that order. Stats.cpp's four blocks are a lead for the same change, but 55a780 is count-fragile, so it needs
`try-func.py --all`.

**Landed for four more files (stw, #3665):** Stats.cpp's four blocks (18 `extern` declarations at the top and
definitions after their users) became `static TweakFloat`s right before each user, at the DWARF's decl_lines
(2575-2579, 2668-2671, 2705-2708, 2773-2777), same bytes, and their 18 `?X@@3MB` alias rows went (55a780's count is in
[11-21-0531](2026-11-21-0531-a-count-fragile-function-sees-only-the-symbols-ahead-of-it-so-pads-after-it-do-nothing-and-moving-a-declaration-past-it-is-a-lever.md)):

```cpp
// libGTASA's DWARF: TweakFloats of this file (no DW_AT_external), declared at 2575-2579, right before UpdateStatsWhenCycling
static TweakFloat CYCLE_SKILL_SPEED_STD = 0.2f;
static TweakFloat CYCLE_SKILL_SPEED_INAIR = 0.05f;
```

TaskCarAccessories.cpp's `PLANE_ROLLOUT_TIME` went the same way (DWARF 3601, before ProcessPed at 3603). WeaponInfo.cpp's
`HEAD_RANGE_MULT`, an extern with its value in asm, became `static const float HEAD_RANGE_MULT = 0.04f;` before
GetTargetHeadRange (DWARF 189/191), and a used-once `static const float` still came out as the file's own named
`.rdata` (872ce8, after the header constants), so its asm piece went and the data row grew from 12 to 16 bytes.
The same holds for `.data`: AEWaterCannonAudioEntity.cpp's nine `extern "C" float`s became plain `static float`s,
one per line in three groups (DWARF 31-33, 35-37, 39-41, plain float, no `DW_AT_external`), and cl kept their
definition order in `.data` (8cc278) as it does for `extern "C"` definitions; the aliases became
`__local_src_..._NAME`.

**Spell it as the DWARF types it, and include the typedef's header (aud14, #3678):** `HEAD_RANGE_MULT`'s
`static const float` was the same bytes but not the original's spelling. libGTASA's DWARF types it with the `TweakFloat`
typedef, whose decl_file in WeaponInfo.cpp's unit is Core/Entity.h:23. WeaponInfo.cpp didn't include Entity.h, so the
typedef spelling needed the header too. Android's WeaponInfo.cpp includes it after WeaponInfo.h, and the DWARF's
decl_file backs it:

```cpp
#include "WeaponInfo.h"
#include "../Core/Entity.h"  // as Android's (TweakFloat's: libGTASA's DWARF has the typedef from Entity.h here)
...
static TweakFloat HEAD_RANGE_MULT = 0.04f;
```

Same bytes (whole-file try-func), and crO's cwpredict said ALL KEEP for the include. Before respelling a type to a
typedef, check that the unit already sees the typedef. If not, the DWARF's decl_file names the header to include.

**Class static const members, and the ints first (datJ, #3702):** PedIntelligence.cpp's `.rdata` 86c8a8-86c948 is
the scanners' `static const` members in libGTASA's `.rodata` order, which is also their DIE order and Android's
definition order (Android PedIntelligence.cpp:57-76, 1014-1019). That holds although our file's functions aren't in
the original's order (the sexy ped and fire scanners come first here). datJ defined 13 missing members from Android,
plus the DWARF's file-scope `g_HalfPedHeight` (DWARF line 1158) between the vehicle and building constants, where the
exe has it (86c8e8). It put all of them in one block at PedIntelligence.cpp:74-106, and 32 alias rows in 11 units
went. Same bytes. The block has to come ahead of every use of an `int` member: cl folds an int whose value it has
already seen, and it reads a float from its storage either way.

**A block the exe puts ahead of one that's read earlier (datM, #3764).** Camera.cpp's `.rdata` 862f04-862f98 has
seven constants (`M16_1STPERSON_*` x4, `fCameraNearClipMult`, `CAM_2PLAYER_COLSWING_*` x2) ahead of the `TWOPLAYER_*`
block. libGTASA's DWARF defines them in that order too (Camera.cpp:5890-5896 and 7705-7706, with `TWOPLAYER_` from
8053), and so does Android's text (4665-4673, 6130-6132, 6413). On datM's tree the `TWOPLAYER_` block's readers came
first, so the seven couldn't be defined next to their own readers and still come out ahead of it. Leave the earlier-read block where it is
and move the later-used definitions up, above that block's first use. datM put the seven at Camera.cpp:857-864, just
ahead of the `TWOPLAYER_` ones, and the range is placed (data-coverage: 0x94 fewer `.rdata` bytes unplaced). Only the
definitions that cross one of the unit's count keys move counts. The four M16 constants and the near clip were
already above Camera's keys and cost 0. The two `CAM_2PLAYER_` floats crossed them and cost +2 on every Camera key,
and Camera's room went from -8..+2 to -10..+0. So check with cwprobe which keys a move crosses before taking it. The
placement made 37 `__local_src_Game_Core_Camera__*` alias rows unused, and they were removed. (#3774 has since put
Camera.cpp's definitions in the original's emission order, and the block now comes ahead of every reader.)

**Update (2026-11-27, rdl and mvt):** this is the order inside the file's one plain `.rdata` section. The sections of
a unit's file-scope data (that one, `.data`, selectany GUIDs, a table's string COMDATs) come out in reverse
definition order, each where its last-defined member is, a function's literals and statics with the function, and a
precompiled constant's section ahead of the unit's own
([11-27-0958](2026-11-27-0958-cl-13-writes-a-units-file-scope-data-in-reverse-definition-order-and-a-functions-literals-with-the-function-so-rdata-order-is-evidence-for-emission-order.md)).
Inside the section it's first-declaration order: an `extern` declaration in a header moves a constant to the front
([11-27-0958](2026-11-27-0958-three-identical-unread-tables-in-three-units-data-are-a-headers-static-table-and-cl-13-writes-a-units-constants-in-first-declaration-order.md)).
