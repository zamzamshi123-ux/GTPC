# Moving a global past a function renumbers its static guard, so rename the config/data row and check it with reorder.py's renames()

Family: tools

**Symptom:** a move of global definitions within a .cpp builds with the same bytes in every section, but a
config/data row no longer names a symbol of the object. cl 13 numbers a unit's `$S` guards and `_$E` functions in
definition order, so a global moved past a function with a function-static changes that static's guard name. own18's
#4326 moved specialfx.cpp's `C3dMarkers::ms_directionArrows` ahead of DirectionArrowsInit (Android's :194; now
src/Game/Renderer/specialfx.cpp:221) and `CMirrors::MirrorNormal` in with CMirrors's functions (Android's :2306).
AddWeaponStreak's guard went from `?$S34@?1??AddWeaponStreak@CSpecialFX@@SAXH@Z@4IA` to `?$S32@...`, and MatLTM's atexit
function from `_$E35` to `_$E33`. Both moves were needed: `.bss` lays out arrays with constructors in definition
order, so moving `ms_directionArrows` alone put it after `MirrorNormal`, and the objects whose `.bss` is laid out as the
original's fell from 349 to 324.

**Try:** rename the row by hand, in the same commit, "as reorder.py does". That's the documented step
([decompiling.md's reorder.py item](../decompiling.md#linking-with-link-70),
[11-23-0806](2026-11-23-0806-a-files-declarations-among-its-functions-block-its-reorder-and-can-be-gathered-ahead-of-them.md),
[11-20-1814](2026-11-20-1814-an-extern-then-a-later-definition-orders-bss-by-the-definition-and-a-constructed-one-costs-numbers.md)),
and the maintainer's #3937, #4122, #4135, #4175 and #4181 did the same. No tool does it for a global move: reorder.py
only moves function definitions, data-rows.py only places new rows (its `--grow` is for a section grown at its front),
and #1174's stable `_$E[...]` keys cover initialisers and atexit functions in config/matched and config/aliases, not
guards in config/data. That's why `_$E35 → _$E33` needed no edit: it's keyed as
`_$Ed[?MatLTM@?1??AddWeaponStreak@CSpecialFX@@SAXH@Z@4VCMatrix@@A]`.

To check a hand rename, run reorder.py's own `renames(source, old_object, new_object)` (tools/reorder.py:797)
read-only on the objects before and after, with the config names of the base commit. aud131's `fm/aud131/kit/rn.py`
does that (#3750 [7240246005](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7240246005)), and
for #4326 it returns exactly `{?$S34@...: ?$S32@...}`, the row own18 wrote
(config/data/Game/Renderer/specialfx.csv:27). It pairs a scope's guards in their numbers' order and raises for a
missing name that isn't a guard, so it also catches a move that loses a symbol. Then check `.bss` with link7's "laid
out" line (section 0004) and `.CRT$XCU`, which stayed `_$S2 .. _$S12, _$S23` here. A `?$S[scope]` key in tools, as
#1174's are for `_$E`, would end these renames. That's a lead for the maintainer, not something agents can change.

Both places are backed by libGTASA's `.bss` order. The globals' definition DIEs have no decl_line, but the CU's global
list (clang's emission order, matching its addresses) runs the user-marker globals, `ms_directionArrows` (libGTASA's a59fc0),
AddWeaponStreak's MatLTM, the TrafficLights tables, and then the CMirrors block with `MirrorNormal` (libGTASA's a5a148; ours is
at src/Game/Renderer/specialfx.cpp:2460). Android's specialfx.cpp dates from #939 (2026-10-31), a week before PC's
(#910, 2026-11-07), so it isn't a copy of ours.
