# Under /Yu a unit's function order depends only on what the .pch holds, and /Yu itself decides the .bss, so adding units to NO_PCH_UNITS loses their .bss

Family: tools

**Symptom:** a unit comes out nearer the original's function order when it's compiled without the precompiled header,
with the same bytes, so it looks like a candidate for tools/build.py's `NO_PCH_UNITS` (tools/build.py:200, 17 units
today, from pchm's sets A and B:
[11-25-0139](2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md)).
But no `/Yu` and `/Yu` of an empty header aren't two settings for the function order. They're one.

**Measured** (pchx, research only, #3751 [7242662775](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7242662775),
on main 7f5060fbe; zsrv's scratch `fm/pchx-result.txt`, kit `fm/pchx/r2/kit/np.py`). Every unit was compiled by hand
with build.py's flags. The `/Yu` setting with a `.pch` made from event.cpp's `/Yc`, as build.py makes it, gave
build/src's objects byte for byte in all 372 units, so it is main. Then:

- **Function order:** no `/Yu` (no `/FI` either, as NO_PCH_UNITS are compiled) and `/Yu` of an empty header give the
  same order in all 366 units that compile both ways, own functions and copies alike. So the order depends only on
  what is precompiled: a body in the `.pch` holds its caller when its offset is past the caller's key
  ([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)),
  and an empty `.pch` holds nothing, like none at all.
- **`.bss` order:** `/Yu` being on decides it. Over the whole tree, against the original's addresses (`origdata.py`:
  the exe's dword at each matched function's DIR32 relocation, minus the addend, plus config/data):

  | setting, every unit | copies and own out of order | own | `.bss` symbols out (units changed) |
  |-|-|-|-|
  | main (`/Yu` precompiled.h) | 326 | 50 | 5 (1: event.cpp, the `/Yc` unit) |
  | no `/Yu` | 501 | 237 | 1,442 (268) |
  | `/FI`, no `/Yu` | 531 | 237 | 1,503 (271) |
  | `/Yu` of an empty header | 501 | 237 | 55 (23) |

  Among the 23 the empty `.pch` changes are units whose own header has to be precompiled for their `.bss`
  (entryexits, specialfx, streaming, AnimManager, loadingscreen, tag, weather, Timer: the
  [11-20-0421](2026-11-20-0421-a-real-precompiled-header-frees-header-touched-bss-but-no-header-list-lands-as-the-tree-is.md)
  kind).

**Try:** don't extend NO_PCH_UNITS. Every unit outside the list whose order gets better without `/Yu` loses its `.bss`
order to it: 57 of pchx's 64 focus units, and all 17 of the units a smaller `.pch` frees (WeaponInfo 3 symbols out,
fluff 4, Physical 2, IplStore 6, carctrl 3, Collision 11, Timer 17, AEPedSpeechAudioEntity 19, and so on). The units
already on the list come out the same under an empty `/Yu`, order and `.bss` both, so nothing tells their two
settings apart. Where a unit needs fewer precompiled bodies and keeps `/Yu`'s `.bss`, the lever is a second, smaller
`.pch`, not no `.pch` ([the second `.pch` file](2026-11-28-1901-a-second-maths-free-pch-for-17-units-measured-in-process-with-a-control-gains-24-copies-and-24-kb-of-image-and-is-the-maintainers-build-decision.md)).
The other one-`.pch` levers explain few units: pcho's C1 (weather.h out) fits 3, with count flips in 6 units, and C2
(Streaming.h out) fits 6 but breaks streaming's `.bss` and takes IplStore 11 → 16.
