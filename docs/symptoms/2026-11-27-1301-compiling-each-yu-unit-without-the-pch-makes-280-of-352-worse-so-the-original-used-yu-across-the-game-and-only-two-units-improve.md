# Compiling each `/Yu` unit without the `.pch` makes 280 of 352 worse, so the original used `/Yu` across the game, and only two units improve

Family: tools

**Symptom:** a unit's copies or own functions come out closer to the original's when it's compiled without the
precompiled header, and it looks like a candidate for build.py's `NO_PCH_UNITS` (#4153's exception list), or like
evidence that the original built some units without `/Yu` (#4010's script9 and Radar questions).

**Try:** check the unit against pcc's census before proposing it (2026-11-27, #4010 7217597626, pointer on #3750
7217601287; measured on a3df417f6, zsrv's scratch `fm/pcc/`, full lists in `fm/pcc-result.txt`). Each of the 358 game
cl 13 units on `/Yu` (not the 15 `NO_PCH_UNITS` and not event.cpp's `/Yc`) was compiled the way `NO_PCH_UNITS`
compiles one (no `/FI`, `/Yu` or `/Fp`), readied as build.py readies it, and compared with main's object by section
(data, relocations, defined externals; `canon.py`, which agrees with diffobj.py on a build of all 303 readied units).
Units with no byte difference were then linked (build.py, `link7.py --compare`) for own functions, seq3 and `.rdata`
bytes off per object.

| result | units |
|-|-|
| doesn't compile without the `.pch` (our text relies on its headers) | 6: AEDataStream, AEWaveDecoder, Globals, Profile, hud, cranes |
| worse, bytes: a `.bss`/`.data` section larger than the original's | 49 (Radar 8272 → 8276, Timer 100 → 112, loadingscreen 272 → 280, script 333008 → 333020, World 125992 → 126008, ...) |
| worse, bytes: `.bss`/`.data` order or code relocations differ | 219 (152 of them the six header-constant initialisers' `.bss` order) |
| same bytes, worse order | 12: Placeable (own 0 → 4, seq3 3 → 11), Vector (own 0 → 2), QuadTree (own 0 → 2), ColSphere (seq3 1 → 4), AEDoorAudioEntity, ColLine, autopilot, General, Range2D, Range3D, AESmoothFadeThread, hud_colour |
| same bytes, neutral | 70 |
| same bytes, **better** | **2**: AnimBlendNode.cpp (seq3 5 → 3: CQuaternion's Copy, Scale, `operator=` and DotProduct copies at the original's 4cf990-4cfa00) and AEFireAudioEntity.cpp (seq3 1 → 0: CAESound::SetFrequencyVariance at 4dcf10, the whole object at the original's address) |

So 280 of the 352 that compile are worse or byte-different without `/Yu`: the original was built with `/Yu` game-wide.
The two improvers together: build `matches`, try-func 0 failed, check-relocation 0, own 18 = 18, seq3 923 → 920,
`.text` in place 0x3c45f6 → 0x3c46be (90.38% → 90.39%), objects at the original's address 722 → 723, `.rdata`
0x40ba8 the same. Neither has a `.bss` that can tell `/Yu` apart, so the census can't say whether the original built
them without it. Adding them to `NO_PCH_UNITS` is a tools/build.py change, the maintainer's.

**Why `.bss` grows without `/Yu`.** In the 49, every dynamically initialised constant of a header the unit parses is
emitted, and the section gets bigger than the original's; under `/Yu` the unit's objects have the original's size.
(This fits aud104's `.rdata` detail for precompiled constants: under `/Yu` a read one is laid out at the end of the
unit's plain `.rdata`, after its own, and an unread one isn't written, as in
[11-26-1438](2026-11-26-1438-under-yu-a-units-own-static-consts-come-out-in-definition-order-and-precompiled-ones-after-them-in-reverse-of-first-reference.md).)
In 152 of the 219 the six header-constant `_$E` initialisers write the unit's `.bss` block in another order: script4's
block at da951dc, offsets 0, 4, 8, 12, 16, 20 in the original, comes out as 4, 8, 12, 0, 20, 16. That's the
maintainer's Q5 finding for script9
([11-26-1438's rulings](2026-11-26-1438-the-maintainers-rulings-of-2026-11-26-fakematch-issues-close-only-when-no-tag-is-left-2167s-statics-are-readable-and-script9-was-built-with-the-pch.md)),
game-wide.

**#4010's units.** script9 without `/Yu`: bytes differ (Q5's `.bss` order), own 0 → 3, seq3 10 → 13. Radar can't be
readied (`.bss` +4, airstrip_location's section); rdl's `.rdata` reading of COLMISSIONMARKER stands, but the bytes
rule it out. StencilShadows, Shadows, PedAttractor and AECollisionAudioEntity differ in bytes too. The only units whose
own count gets better without `/Yu` are Timer (1 → 0), loadingscreen (2 → 0) and font (1 → 0), the three whose `.bss`
proves `/Yu`. Copies get better while the bytes differ in AnimManager (seq3 15 → 5), IplStore (29 → 20) and carctrl
(24 → 20): a lead on what the original's precompiled.h held (pchc's), not a list candidate.

The earlier ruling, quoted exactly. pchm2 on #3750
([7162691683](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7162691683), 2026-11-25 12:40Z):
"No second project's settings to propose. The only setting that fits is `/Yu` of a precompiled header holding no
header at all, not even the CRT's. That would be a per-file setting under another name, describing cl 13's emulation
rather than the original." #4153 then added the one exception list, whose rule is the same bytes and `.bss` with
function order closer. The census is consistent with both: AnimBlendNode.cpp and AEFireAudioEntity.cpp are the only
units left that pass #4153's rule.
