# No way of making or using the precompiled header frees the seventeen units without freeing the original's holds elsewhere, as both lie on one axis

Family: tools

**Symptom:** pchm's 17 units (16 on pch2's re-measured list) have functions that wait to the end of the
unit for a precompiled inline, where the original emits them in place
([11-25-0139 (seventeen units)](2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md)).
`/Yu` of an empty header frees them but isn't the original's build (pchm2), and with no `/Yu` the `.bss` breaks. So
you look for another way of making or using the game's precompiled header that leaves the inline ready for these
callers while the `.bss` still follows `/Yu`.

**Try:** don't: pchx (2026-11-25, research only, #3750 comment 7170774523, main 3557cd16f) ruled out every
configuration it could build. It compiled all 371 cl 13 game units by hand with build.py's flags (kit
`~/.cache/gtasa-pc/fm/pchx/kit/var.py`, `s17.py`) and compared each object with build/src's: own functions out of place
(late.py against config/matched, the same 121 as `link7.py --compare` on that main), bytes and relocations, and the
`.data`, `.bss` and `.rdata` symbol order. Main's own setting reproduced exactly (121, no differences). The 17 have 36
of the 121, the other units 85.

| configuration | the 17 (36) | the rest (85) | `.bss` changed | verdict |
|---|---|---|---|---|
| event.cpp taking the held inlines' addresses above its `#pragma hdrstop` (their COMDATs in event.obj) | 36 | 85 | 0 | no effect |
| the `.pch` made from build.py's two-line `PCH_UNIT` instead of event.cpp | 36 | 85 | 0 | identical |
| the creator alone with `/Od`, `/Ob0`, `/GX-` or `/Ox` | 36 | 85 | 0 (bytes change under `/Od` and `/GX-`) | no effect on order |
| `#pragma hdrstop` part-way: the first 1, 4, 8 or 14 headers precompiled, the rest parsed by each unit | 2, 2, 23, 27 | 310, 310, 327, 216 | 21, 18, 15, 9 units | rejected |
| N unused inline functions parsed right after the `.pch` (N = 5, 25, 100, 400, 1600) | 35, 27, 22, 2, 2 | 85, 114, 316, 307, 310 | 0-4 | rejected |
| `/Z7` on both sides; `/Zi` with one shared pdb | 37; 37 | 104; 104 | 0 | worse |
| `/FD` on both sides; `/Ox /GF /Gy` for `/O2` on both sides | 36 | 85 | 0 | identical |
| each unit its own creator (`/FI` + `/Yc<header>`) | 36 | 98 | 271 | rejected |
| `/Yu<header>` then `/Yc` with no name, per unit | 2 | 310 | 271 | rejected |

Why nothing separates them: under pch5's rule a caller waits while the inline's offset in the `.pch` is past the
caller's own offset in the unit's IL
([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)),
so anything a unit parses ahead of its own code gives every unit the same head start. A partial `hdrstop` list, a
common header parsed after the `.pch` and a forced include after it are all that. Twenty-five filler inlines free 9 of
the 36 but already hold Ped.cpp (2 to 13), TaskGoTo.cpp (1 to 6) and carai.cpp (0 to 5), and every setting that frees
all 17 lands at 2 and 307 to 310, with the same 61 units losing holds the original has (AEVehicleAudioEntity.cpp 0 to
26, Camera.cpp 14 to 30, fx.cpp 0 to 11, Placeable.cpp 0 to 4). The 17's missing holds and the original's holds
elsewhere are on one axis, so no game-wide setting can give both.

Two further results close pchm2's leads. The creator's side never moves a function: COMDAT copies in event.obj, or the
creator's own options, leave all 121 where they were (pch5 found the same in a scratch pair). And any per-unit `/Yc`,
named, or with no name after `/Yu`, gives the creator's `.bss` (event.cpp's) in 271 units. What is left is per unit, as
pch5 concluded: what each of the 17 had ahead of its held functions in the original (pch6 found nothing backed that
fills their deficits, [journal 2026-11-25-1900](../journal/2026-11-25-1900-pch6-matrix-cpp-in-androids-order-and-what-pchms-units-are-short-of.md)),
or a C2 that doesn't compare these two offsets. The `.bss` half has its own file:
[11-25-1846 (bodies)](2026-11-25-1846-a-headers-bss-effect-needs-its-inline-bodies-in-the-pch-so-a-precompiled-class-whose-bodies-each-unit-parses-breaks-the-bss-as-if-the-header-were-out.md).

**Issues:** none. It answers #3750's open question on the 17 units: no build setting is proposed.
