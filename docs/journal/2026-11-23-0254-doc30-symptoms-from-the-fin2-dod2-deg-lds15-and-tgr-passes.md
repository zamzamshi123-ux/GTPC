# 2026-11-23: symptoms from the fin2, dod2, deg, lds15 and tgr passes (doc30)

**Done:** wrote up the rules from fin2 #3861, dod2 #3862, deg #3869, lds15 #3870 and the tag re-tests tgrA and tgrB
(no PR) that no symptoms file had yet. I worked on origin/main a6c708b58, which has all four PRs merged. I checked the
claims against that tree and against libGTASA (`tools/lines.py --cols` and `llvm-dwarfdump` in ../gtasa-android).
Physical.cpp's CU (0x9d7474) has the `CTrailer *` pointer type 0x9e2372 with nothing referring to it.
AvoidTheGeometry's row 8873 has the PI multiply and the divide at 35 and the half's multiply at 34. ProcessPlayerProp's
row 6359 is [29 45 82], ProcessSwingingDoor's three zero stores are at 6811:10, and ProcessCommands800To899's
conversion is at 1398:26.

New files:

- classes: [clang emits the type of every explicit cast](../symptoms/2026-11-23-0230-clang-emits-the-type-of-every-explicit-cast-so-an-unreferenced-pointer-type-in-a-libgtasa-unit-is-a-cast-in-that-units-code.md)
  is fin2's CTrailer cast.
- order: [a macro's operations take the macro name's column](../symptoms/2026-11-23-0230-a-macros-operations-take-the-macro-names-column-and-an-operator-outside-it-keeps-its-own-so-the-columns-show-the-operand-order.md)
  covers deg's `0.5f * DEGTORAD(fFOV)`.
- order: [clang reuses a repeated conversion's value only for the same expression](../symptoms/2026-11-23-0230-clang-reuses-a-repeated-conversions-value-only-for-the-same-expression-so-a-conversion-with-no-row-of-its-own-has-the-form-of-the-one-it-reuses.md)
  covers deg's script4 SetHeading.
- tools: [a header inline's parameter type is in its mangled name](../symptoms/2026-11-23-0230-a-header-inlines-parameter-type-is-in-its-mangled-name-so-retyping-one-that-config-matched-lists-breaks-the-build-with-identical-code.md)
  is lds15's SetVehicleClass.
- locals: [one row at a declared name's column is an aggregate initialiser](../symptoms/2026-11-23-0230-one-row-at-a-declared-names-column-for-several-element-stores-is-an-aggregate-initialiser.md)
  is tgrA's #1640.
- tools: [the open FAKEMATCH tags resisted every evidence source](../symptoms/2026-11-23-0230-the-open-fakematch-tags-resisted-every-evidence-source-of-the-last-passes-so-what-keeps-them-open-is-on-cls-side.md)
  is the tag re-test result for tgrA and tgrB.

Extended rather than duplicated:

- 11-22-1158 (declaration costs): a row for a class template's forward declaration (1), and dod2's six free
  constructor declarations, which the table's ctor row already prices at 0.
- 11-21-0444 (cwpredict): dod2's two UNKNOWNs that kept, and the Stats-late leads waiting for try-func.
- 11-19-2311 (count payments): dod2's group search (EventHandler's +2..+10 hole), what it landed, handy.h's four
  spent removals, the rooms after #3862 and what is still blocked.
- 11-23-0047 (cl 13 folds `x * PI / 180.0f`): deg's sweep and landings, and its two contradicted sites
  (Process_AimWeapon, Bike.cpp's pair), where the macro's brackets change cl's x87 order.
- 11-23-0047 (loop bound's column): lds15's swapped operands, which correct the LEAKAGE entry, and the landed
  NUM_BIG_MESSAGE_ROWS.
- 11-22-2235 (icl's kit): tgrA's `decl` false positive when both sides wrap the declaration.
- 11-20-2154 (for-init block): fin2's three landings and classify.py's kind check.

**Learned:** fin2's result file gives ProcessCollision's rows as 358, 363 and 368, but they are numbered from
somewhere else. lines.py has them at Physical.cpp:1495:47, 1500:41 and 1505:44, and the file cites those. lds15 called
SetVehicleClass's matched row a functions.csv row. It's in `config/matched/Game/Core/FileLoader_overlay.csv:24`. deg
changed 16 functions in 11 files; the brief said 13.

**Decided:** lds15's `a + b` against `b + a` note (Transmission gear 1) stays in its result file, as one site isn't a
rule. tgrB's process note on #2933 is
coordination, not a rule.

**Next:** try-func the Stats-late declarations (dod2's UNKNOWNs). Try the PCH-35 combination on AEPoliceScanner,
Camera and carctrl. #3818 tags for Process_AimWeapon and Bike.cpp's DEGTORAD sites. The maintainer still has to rename
SetVehicleClass's matched row for the DWARF's `VehicleType`.
