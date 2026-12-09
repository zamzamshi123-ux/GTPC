# A new block renumbers a function's static locals, and only the full link sees it

Family: tools

**Symptom:** after wrapping part of a matched function in an `else { }` or a block of its own, `try-func.py` over the file
says `0 failed`, but `build.py` fails to link with `undefined reference to `_local_src_..._?name@?N??Function@...``. cl
numbers each scope it opens in a function and puts the number of a static's scope (`?3?`, `?FL@`) in the static's
decorated name, so a block opened ahead of a static renames it (and its `$S` guard), even when the static itself stays where
it was. try-func compares by address and doesn't notice; the alias row in `config/aliases/<unit>.csv` still carries the old
name. Seen in scopal2: `CCam::Process_M16_1stPerson` (5105c0, `?3?` to `?5?`, `?FL@` to `?FN@`, `?KH@` to `?KJ@`),
`Process_1rstPersonPedOnPC` (50eb70, `?P@` to `?BA@`), `CBike::ProcessEntityCollision` (`$S15@?8?` to `?9?`),
`CTrain::DoTrainGenerationAndRemoval` (`?DG@` to `?DI@`), `CTaskComplexWalkRoundObject::CreateFirstSubTask` (`?7?` to `?9?`).

**Try:** after any scope change, look for `__local_src_...?name@?N??...` lines in try-func's output that have no alias row
(compare them with every row of `config/aliases`), rename the rows to the new numbers, and run the full
`build.py`. A static kept ahead of the new block keeps its number (50eb70's InitialHeadPos). Related: libGTASA's DWARF lists
a function's statics at function level whatever block they're declared in, so a `[no location]` local the DWARF puts at
function level on a line inside a block can be a static (51c760's `theCameraRoughDistToGround` is the static 30.0f PC had as
`unk_8ccdb8`), or a constant clang folded (621e00's `minSpeed`, 687f30's run-speed constant, 4a2c40's fade bounds,
533790's three axes); neither is evidence of function scope.

Moving a static's own declaration renumbers it the same way, as does making a file static a function static. Take
the new decorated name from try-func's `__local_src_...` mapping lines before you edit the alias and data rows; don't
work it out. inv (#3711) moved PreRenderAfterTest's static below `angleWobble` and named it `wobbleDepth`, and its
`?1?` became `?GE@` (config/data/Game/Peds/Ped.csv:48, config/aliases/Game/Peds/Ped.csv:167). nol5's PedIK statics
got `?CJ@` and `?BG@`
([11-20-1706](2026-11-20-1706-a-file-scope-global-moved-into-its-function-as-a-static-keeps-cl-13s-bytes-but-needs-its-own-data-row.md)).

Since #2746 placed function statics' data, the data row carries the decorated name too, and `build.py` stops on it
before the link. sel (#3732) wrote `CAutomobile::UpdateWheelMatrix`'s `fAckermanSteer` ternary (Automobile.cpp:5684)
as the `else { if (fRhsWheel < 0.0f) ... else ... }` libGTASA's select rows show (6994:4, 6999). The splice and
try-func both matched, but the new block comes ahead of `COMBINE_MIDDLE_WHEEL_SIZE`/`_POS` (Automobile.cpp:5709-5710),
which renames their `?DM@` scope, and config/data/Game/Vehicles/Automobile.csv:52-53 still has
`?COMBINE_MIDDLE_WHEEL_POS@?DM@??UpdateWheelMatrix@CAutomobile@@QAEXHH@Z@4MA`. It was reverted, a lead that needs both
data rows renamed with it.

sel2 (#3747) landed it with the rows renamed to the numbers try-func's mapping lines gave: `?DM@` became `?EA@`
(config/data/Game/Vehicles/Automobile.csv:52-53). **An unbraced if/else renumbers them too.** No braces are needed:
replacing a ternary with `if (...) x = A; else x = B;` renumbered every static after it, so cl counts a scope for an
`if` or its arms whether or not they're braced. sel2 found it in `CVisibilityPlugins::RenderWeaponPedsForPC` (732f30). The `boneTag` ternary
became an unbraced if/else (VisibilityPlugins.cpp:240-243), and the three statics below it moved from `?P@` to `?BC@`
(`trans`, `axis`) and from `?M@` to `?P@` (`parachuteOffset`). Their rows were renamed with it
(config/data/Game/RwStuff/VisibilityPlugins.csv:5-7). So after any ternary-to-if/else change, check try-func's
`__local_src_...` lines for a function with statics.

**How the number is spelt (stc, #3762).** The scope number in `?name@?N??function...` is MSVC's encoded number: a single
digit for the first ten (`?0?` to `?9?`), and above that hexadecimal written with the letters A to P, ending in `@`
(`?L@` is 11, `?CL@` is 0x2B). So keep the trailing `@` when you rename a row, and expect a digit to become letters
once a function has enough scopes ahead of the static. GetFatAndMuscleModifier's statics went from `?1?` to
`?L@`...`?CL@` when stc braced its cases (config/data/Game/Core/Stats.csv:142-168).

**An `else if` turned into `else { if }` renumbers them as well (brc, #3775).** Changing an else-if chain's nesting
([11-22-0207](2026-11-22-0207-an-else-if-conditions-column-is-four-past-an-if-nested-one-tab-deeper-in-an-else-so-the-head-row-tells-the-two-chains-apart.md))
adds or removes a scope, and brc renamed 11 data rows for it: `CPlane::PreRender`'s eight (`?KH@` to `?KI@`, `?KF@` to
`?KG@`, `?KA@` to `?KB@`, `?JL@` to `?JM@`; config/data/Game/Vehicles/Planes.csv:28-35), `CMenuManager::UserInput`'s
two `LastKeyPress` rows (`?GG@` to `?GH@`, `?GP@` to `?HA@`; Frontend_PC.csv:132-133) and
`CTaskSimpleUseGun::FireGun`'s `nDuration` (`?BP@` to `?BO@`, one scope fewer, as its chain went flat;
TaskAttack.csv:153).

**An `&&` split into nested ifs renumbers them too, and the `$S` guard has a data row of its own (and, #3819).**
Splitting `if (a && b)` into `if (a) { if (b) ... }`
([11-20-1531](2026-11-20-1531-an-ifs-last-test-takes-the-row-of-the-conditions-start-which-tells-one-multi-line-if-from-nested-ifs.md))
opens a block. In CHeli::ProcessControl it moved `TWEAK_HELI_FIRE_PAUSE` from `?EM@` to `?EP@`
(config/data/Game/Vehicles/Heli.csv:21). In CCarGenerator::DoInternalProcessing it moved `vecHotDogPedOffset` from
`?FM@` to `?FP@`, and its constructor's guard `?$S13@?FP@??DoInternalProcessing@CCarGenerator@@QAEXXZ@4IA` moved with
it (config/data/Game/Vehicles/cargen.csv:7-8). and's first commit renamed only the static's row, and the guard's needed
a second commit. So when a static has a constructor, rename both rows: grep config/data for the old scope number, not
only for the static's name. Camera's fragile Process_DW_BirdyCam (51b850) and CWorld::TriggerExplosionSectorList would
renumber statics as well; neither was landed.

**One split can move the number by more than one (and2, #3828).** Don't work it out by adding one. and2's
`&&` split in CHeli::PreRender moved `EXTRA_HELI_ROTOR_SPIN_SPEED_MULT` from `?BC@` to `?BF@`
(config/data/Game/Vehicles/Heli.csv:20). CProjectileInfo::Update's statics went from `?HE@` to `?HH@`
(config/data/Game/Weapons/ProjectileInfo.csv:9-10). Both moved by three. The full build names the row it can't
place, and try-func's `__local_src_` lines give the new name. aud25 (#3837) confirmed try-func maps both renamed
rows (8d33a0, 8d6104/8d6108).

**Braces put round an unbraced arm to hold a new local renumber them too (pad2, #4067).** Paying a pad with used
locals
([11-24-0813](2026-11-24-0813-an-incremented-local-pad-can-yield-to-one-used-bool-holding-a-compare-and-a-dead-temporary-or-dead-calls-to-a-few-used-locals.md))
can need a local inside a single-statement `if` arm, and the declaration needs braces round the arm. pad2's `fMinZ`
in CRope::Update's `if (bSitOnGround)` arm (Ropes.cpp:579-580) matched under whole-file try-func, which said 0 failed.
But the new block comes ahead of the static `RelHookWeightHook` (Ropes.cpp:637), whose data row still has
`?RelHookWeightHook@?CN@??Update@CRope@@QAEXXZ@4MA` (config/data/Game/Core/Ropes.csv:13). build.py stopped at its
data step: "isn't in a data section". The arm was already an `if`'s, so the braces themselves, with the declaration
inside, added the scope. pad2 kept to brace-free locals instead. After a payment that adds braces, run the full
build, or rename the rows from try-func's `__local_src_` lines.

**It also decides between two readable forms of a DWARF local (aud51, #4100).** cmk2 (#4098) added M16_1stPerson's
`bZoomIn` (the DWARF's 5968, no location) as `bool bZoomIn;` and set it inside the test, `else if ((bZoomIn =
CPad::GetPad(0)->SniperZoomIn()) && ...)` (Camera.cpp:2007, 2015), because PC calls SniperZoomIn only when not zooming
out. aud51 tried the form that reads it by name, `else { bool bZoomIn = ...SniperZoomIn(); if (bZoomIn && ...) ... }`.
try-func over Camera.cpp said 0 failed, but build.py stopped with "isn't in a data section". The new block comes
ahead of the function's later statics (`M16_1STPERSON_STICK_RATE_UP`/`DOWN` at Camera.cpp:2136, `alphaLimHeliCam` at
Camera.cpp:2338). The build named `alphaLimHeliCam`, whose row (config/data/Game/Core/Camera.csv:92) still had the
`?KJ@` scopal2 had renamed it to. #4098's form opens no block, so it was the only same-bytes one found and
it stays. So when you choose between forms that add a local, count the blocks each one opens ahead of the function's
statics. Run build.py before you call a form same-bytes.
