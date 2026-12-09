# Constants in a file's COMDAT block are its literals, and `<limits>` makes every numeric_limits constant

Family: data

**Symptom:** a file's own `.rdata` straddles the asm (data-coverage.py `straddles`): ours is longer than the original's,
and the extra values turn up later, among the file's `__real@` constants, after its vtable and strings (Planes.cpp's
twelve no-plane-zone floats at 871a78-871ab0, with two of them placed from fluff.cpp's copies). Or an unnamed run of
small ints and bools that nothing reads (-307, -1021, 308, 1024, 15, 53, ..., 01 01 01 01) sits between two game files'
`.rdata` (859f90, after script7.cpp's).

**Try:** for the first, the original wrote literals where we have named file-scope constants: written as Android's
literals they become `__real@` COMDATs, each function's last used first (AreWeInNoPlaneZone's second test's four, its
first test's four, then the CVector's two). In AreWeInNoBigPlaneZone this also let Android's own form match, which with
the named constants had been 103 bytes off (#3464), as the literals' symbol numbers aren't the constants'. For the
second, VC7's `<limits>` defines every specialisation's static constants and `_Num_base`'s, `_Num_int_base`'s and
`_Num_float_base`'s as COMDATs wherever it's included (98 sections, read or not), and the first file in link order to
include it has them, after its own `.rdata` when it's included ahead of the game headers. The 1-byte ones can't be told
apart by their bytes, so lay the object's sections out in order at their alignment and compare (dat13, 2026-11-21).

The same holds for a literal that only a dynamic initialiser reads. Init_overlay.cpp's two never-read distances worked
out at startup had invented named constants (`CAM_UNUSED_DIST_1/2`) for their 3.35f and 5.85f. The original has those
two as `__real@40566666` and `__real@40bb3333` at 86ab80 and 86ab84, after the file's last string, not among its named
constants at 86a45c-86a470, and libGTASA's DWARF names no float constants in the file but `MIN_REAL_GROUND_DIST` and
`INIT_TARGET_ZM_CLOSE_IN`. Written as literals in the initialisers (`3.35f - MIN_REAL_GROUND_DIST`,
Init_overlay.cpp:142-144) they land there, with rows of their own (datH, #3687).

**A value two units read is a literal, not one unit's static (datJ, #3702).** PedIntelligence.cpp had an invented
function static `fMinCollisionDot` for 0.923f at 86cd98, but TaskGoTo.cpp's code reads the same address. Only a
COMDAT is shared that way, so it's the `__real@3f6c49ba` of Android's literal `fDot >= 0.923f`
(PedIntelligence.cpp:902, TaskGoTo.cpp:2700). Written as the literal, it got a row of its own
(config/data/Game/Peds/PedIntelligence.csv:33). Object.cpp's 0.0225f at 866fc0 is the same case: PedFight.cpp reads
that copy too, and Object.cpp's literal (Object.cpp:1169) only needed a row (`__real@3cb851ec`).

**Count every copy of the value and its readers (inv #3711, datL #3715).** Where Android's text has a literal and ours
has a named static (or the other way round), look for every 4-aligned copy of the value in `.rdata`/`.data` and count
each copy's readers. The `__real@` COMDAT is the copy most units read. A copy only one function reads is that unit's
own, a static in the original. Three outcomes:

- **Ours is the shared copy, so it's a literal.** CustomBuilding(DN)Pipeline.cpp's invented `SHININESS_SCALE` was the
  exe's only 254.0f, `__real@437e0000` at 86be90. The other references are CustomCarEnvMapPipeline's and
  CustomRoadsignMgr's literal alias rows, so it's Android's literal (CustomBuildingPipeline.cpp:384-387).
- **Ours is a copy of its own, so it stays a static.** PedIntelligence.cpp's `fMinOtherPedVelSqr = 0.25f`
  (PedIntelligence.cpp:894) stays a static although Android writes a literal (:874). Its 86cd94 is a copy only this
  function reads, beside `fTooCloseToQuitDistSqr` at 86cd90, while the shared `__real@3e800000` is 858c84, with 264
  readers.
- **An invented `extern float` on a shared copy is a literal.** A variable would have its own `.data`. World.cpp's
  and FileLoader_overlay.cpp's `extern float gravity` read 863984, Entity.cpp's placed `__real@3c03126f` with 15
  readers, so it's Android's 0.008f (World.cpp:2275, FileLoader_overlay.cpp:2764, 2825). osw.cpp's `fMinusOne` read
  858c1c, AEAudioEnvironment.cpp's placed `__real@bf800000`, so CapturePad has `* -1.0f` (osw.cpp:1757). Their alias
  rows became `__real@` rows (config/aliases/Game/Core/World.csv, Game/win/osw.csv).

inv's per-marker table (`~/.cache/gtasa-pc/fm/inv-result.txt`) gives each invented name's copy and the most-read copy
of its value. datL's `bin/realq.py` asks the converse question of the alias rows: a `__real@` name that resolves to
two addresses in different units means one of them is a unit's own copy, so a static in the original.

**A named constant is always its unit's own copy, so a sweep by address is complete (lit, #3722).** cl 13 reads a
named `static const float` from the unit's own storage, and only a literal reads the shared `__real@` COMDAT:
Collision.cpp's `DISK_MOVEMENT_HIT`/`DISK_NORM_DOTPROD_LIM` (Collision.cpp:81, 83) stay local to the placed
858c00 section (config/data/Game/Collision/Collision.csv:2), and Vehicle.cpp's constant at 871d94 is inside its own
placed 871d88 section (config/data/Game/Vehicles/Vehicle.csv:2). So an invented name on a shared copy needs an alias
row, and checking every non-literal alias row that resolves into `.rdata` (1962 addresses) finds every case. lit found none left after gravity, fMinusOne and SHININESS_SCALE, and
removed 9 stale rows on literal storage (Collision 858c0c/858c10, five in Placeable, one in Stats). The converse is a
literal reading a single-reader copy: TaskAttack.csv:363 sends `__real@3cb851ec` to 86d9c0, a copy only
`CTaskComplexDestroyCarMelee::MakeAbortable` reads (the shared one is Object.cpp's 866fc0), because PC folds
`minSpeed * minSpeed` to 0.0225f there. libGTASA has a function-local static `minSpeed`, and Android's `static const
float minSpeed = 0.15f` gives other bytes, so ours keeps the local constant with an RV note (TaskAttack.cpp:4366-4373 (at 6963fb736)).
