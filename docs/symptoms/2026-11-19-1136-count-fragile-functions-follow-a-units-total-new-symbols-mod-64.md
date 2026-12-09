# Count-fragile functions follow a unit's total of new symbols, mod 64, whatever headers they come from

Family: locals

**Symptom:** a header enum move (anm's AnimationId names in #3428, AE_SOUND_* in AESoundManager.h, eFiringTasks in
TaskAttack.h, RADAR_AIRSTRIP_* in Radar.h) moves a few bytes in other units, and the counts that keep every byte look
like "multiples of 64". The functions are the known ones of [count-fragile
functions](../decompiling.md#count-fragile-functions): Stats.cpp `CStats::ConstructStatLine` (55a780),
ControllerConfig.cpp `GetControllerSettingTextKeyBoard` (52fe10), Init_overlay.cpp `cHandlingDataMgr::LoadHandlingData`
(5bd830), PedGroup.cpp `AllocateDefaultTask` (5f8180) and Camera.cpp `Process_DW_HeliChaseCam` (51a740). The names
#3412, #3420 and #3428 gave (Stats 55a210, ControllerConfig 52f110, Init_overlay "ReadIniFile" 5bccd0, PedGroup
"sub_5f7800") are `build.py`'s file offsets read as addresses (add 0x400c00: 0x15a40f is 55b00f in 55a780), as in
2026-11-14-0544. `try-func.py` names the function.

**Seen (on #3428's branch over ddbdcb1dd):** it's the symbol numbers' period-64 windows, and only the count reaching
each unit counts. `il-dump.py` gives each addition's cost in symbols: an enumerator 1, an enum type (named or anonymous)
1 more, an `#include` 1, and a `(AnimationId)n` cast in a header inline 1, which the enumerator's name in its place
doesn't cost (TaskAnims.h's six casts as names: -6 in Camera.cpp, PedGroup.cpp, EventHandler.cpp, carctrl.cpp). So
AnimationId's last 52 cost 52, AE_SOUND_* 4, RADAR_AIRSTRIP_* 6, the blip shapes 4, eFiringTasks 8, HierarchyIds.h in
Ped.h 96. Pads (`extern int` lines behind an `#ifdef` include hook, swept with `try-func.py --flags /D...`) at
AnimManager.h's AnimationId, AESoundManager.h's top, Ped.h's includes, TaskAttack.h's eGunCommand and Radar.h's
eCoordBlipAppearance give one map per function, the same at each place (shift = pads + 1 for the hook's include) and the
same as a top-of-file `/FI` sweep, so these functions' symbols sit after every one of those headers. ControllerConfig is
the exception against `/FI`: 52fe10 also reads `TheText`, declared ahead of them, and top shifts 1, 39 and 45 keep it
where header ones don't. Shifts at the headers that keep each function (0 to 63; the others differ): Stats 0-2, 6-8, 10,
12-15, 18, 21-22, 24-26, 29-34, 36-37, 39, 41-42, 45-47, 49, 55-56, 63; ControllerConfig 0, the even ones to 14, 16-28,
33-34, 40-41, 46-63; Init_overlay 0-1, 3, 17-63; PedGroup 0-3, 62-63; Camera 0-8, 10, 55-57, 62-63 (518500, 51a740 and
51b120 together); EventHandler 4c2610 all but 27-35; shopping 49b6a0 all but 16-17; train 6f8170 all but 57; carctrl
430050 all but 6-7 and 54-55 (at Ped.h 11-24 too). Which units see which header decides the rest: Stats,
ControllerConfig, shopping, train and carctrl see AnimManager.h, AESoundManager.h and Ped.h only; Camera and
EventHandler TaskAttack.h too; PedGroup Radar.h but not TaskAttack.h (no pad there moves 5f8180); Init_overlay all five.
Additions in two headers add up: pads of 40 at AnimManager.h and 24 at AESoundManager.h, or 31 and 33 at AnimManager.h
and Ped.h, keep every function, where 40 alone moves Stats, PedGroup and Camera; and 1 at Radar.h with 61 at
AnimManager.h keeps PedGroup and Init_overlay (63) but not Stats or Camera (61). Real moves, `try-func.py` on the nine
units: AnimationId's 52 alone moves Stats, PedGroup, Camera; AE_SOUND_* alone Stats, PedGroup, Init_overlay; both (56)
PedGroup only; both with RADAR_AIRSTRIP_* (56 everywhere, 62 in PedGroup and Init_overlay) nothing, and with one cast
named too (Camera 55); with the blip shapes as well Init_overlay (66); with eFiringTasks in place of RADAR_AIRSTRIP_*
PedGroup (56); eFiringTasks alone Init_overlay; with HierarchyIds.h PedGroup, EventHandler and carctrl. #3428's "64 more
in AssocGroupId moves ControllerConfig and PedGroup" was 39: AssocGroupId had only 39 names left to add.

**Try:** before moving names into a header, count what the move costs each unit (`il-dump.py` with and without, or the
move's enumerators plus one per enum and include), find the units it reaches, and pick a set of real moves whose totals
land in every unit's window, measured on the main you merge with: the windows move whenever another header changes. The
set above (52 + 4 + 6, one cast) matched on ddbdcb1dd but moved Stats 55a780 and ControllerConfig 52fe10 once main had
#3426's header additions (a992e6c77). Re-swept on e754aa5c2 (#3434 in too) with AnimationId's 52 in, the extra shifts
that keep each function were PedGroup 10-15, Camera 0-10, 12 and 57-59, ControllerConfig 1, 3, 5, 7, 9, 11-23, 28-29,
35-36, 41-59, 61 and 63, Init_overlay all but 35 and 37-49. What landed (m64, Refs #3105, full build matching on
df6c1b128): AnimationId complete (+52, AnimManager.h), Pad.h's PAD_PHASE_* (the DWARF's Pad.h:35, +13, in place of
Pad.cpp's two `#define`s; it reaches ControllerConfig and Camera, not PedGroup's 5f8180), Radar.h's blip shapes and
RADAR_AIRSTRIP_* (+10, PedGroup and Init_overlay) and TaskAnims.h's six names in place of casts (-6, Camera). Without
Pad.h ControllerConfig moves, and without the casts Camera does. AE_SOUND_* (4) and eFiringTasks (8) found no set on
either main and keep their local copies.
