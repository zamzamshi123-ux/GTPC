# A second, maths-free .pch for 17 units, measured in-process with a control, gains 24 copies and 24 KB of image, and is the maintainer's build decision

Family: tools

**Symptom:** a unit's copies or own functions wait for a precompiled body the original had ready in time, by gaps of
5-18 KB that nothing in the unit's own text can cover (hld3's gaps, and
[the line record file](2026-11-28-1540-an-il-line-record-takes-one-byte-of-line-below-line-128-and-three-from-128-on-so-a-pch-gap-hold-depends-on-the-files-line-numbers-not-only-its-order.md):
not its line numbers either). No `/Yu` breaks the unit's `.bss`
([the /Yu file](2026-11-28-1901-under-yu-a-units-function-order-depends-only-on-what-the-pch-holds-and-yu-itself-decides-the-bss-so-adding-units-to-no-pch-units-loses-their-bss.md)).

**Measured.** pchx (#3751 [7242662775](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7242662775))
found one setting that frees them and keeps everything else: `/Yu` of a second `.pch` with none of the game's maths
headers in it, for 17 units. They are WeaponInfo, fluff, Physical, IplStore, AnimBlendUpdate, carctrl, Collision,
TaskBasic, font, ColModel, script4, script5, script11, FileLoader, FileLoader_overlay, Frontend and
AEPedSpeechAudioEntity, not the 17 of NO_PCH_UNITS. A `.pch` of matrix.h, color.h and Quaternion.h with Timer.h,
Clock.h, FileMgr.h and Draw.h (t7) still holds WeaponInfo's CWeaponInfo(), fluff's CEscalator(), Physical's three and
AnimBlendUpdate's three, so it's Vector.h and matrix.h that decide. pchy priced the options with LINK 7 on main
e6ddd3028 (#3751 [7243282030](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7243282030); zsrv's
scratch `fm/pchy-result.txt`):

| option (units) | copies (cen6) | own | image bytes differ, compact / patched | `.text` in place | strict byte-exact |
|-|-|-|-|-|-|
| main | 324 | 13 | 137,827 / 135,819 | 97.22% | 16,835 |
| A: empty `.pch` (17) | 300 | 12 | 113,665 / 110,762 | 97.70% | 17,423 |
| B: stdio.h, stdlib.h, string.h only (17) | 300 | 12 | 113,665 / 110,762 | 97.70% | 17,423 |
| C: Timer.h, Clock.h, FileMgr.h, Draw.h (16) | 306 | 11 | 113,233 / 110,330 | 97.71% | 17,427 |
| D: C's 16, and B for carctrl and script5 (three `.pch` files) | 301 | 11 | 113,104 / 110,201 | 97.71% | 17,451 |

- `.rdata` in place, `.data`, `.bss` and every matched function's bytes are main's in every option. All 26 count-fragile
  functions stay at their address. Three of them go from pointer-only differences to byte-exact (49b6a0, 52fe10,
  55a780).
- **A and B** fix font's PrintChar (own 13 → 12). **C** also fixes Timer's UpdateVariables (Timer.cpp needs Timer.h
  precompiled for its `.bss`), but changes carctrl's 430050 at shift 0, so carctrl leaves C's set, and script5 with it.
- **B is A's natural form.** A CRT-only "stdafx" gives the same symbol order in all 17 objects as the empty one, and
  it also keeps their `.rdata` symbol order, where the empty one reorders `__real@` constants in carctrl, Physical,
  font and TaskBasic. With math.h added it's far worse (685 copies and own out over the tree, against main's 326/50),
  so math.h's C++ inline overloads are what decide. Nothing proves B was the original's.
- **Rooms** (pchy's `cwalt.py`, own-stream shift): carctrl 430050 -31..+5 → -31..+3 under A or B, and AEPedSpeech
  4e4840 -17..+32 → -31..+29 (C: -31..+11). No other count-fragile unit is in a set, and main's `.pch` is untouched,
  so no other room moves.
- **Not a folder or a library.** The 17 sit at positions 1, 6, 11, 18, 39, 44, 45, 86, 109, 144, 154, 179, 217, 262,
  325, 326 and 358 of the original's 371 game objects, among the others. An empty `.pch` on whole folders gains only
  where NO_PCH_UNITS already are, and Android's includes don't pick them out. That fits a per-file setting in one
  project.
- **Not explained by any `.pch` tried:** cover's CPointList(), StencilShadows' two own functions, Placeable's 2 and
  watercannon. Placeable goes the other way: 2 copies out with matrix.h precompiled, 10 and 4 own without it.

**How it was measured in-process.** `--emulate-order` refuses the swapped objects (LNK1243 on ColModel.obj, "COMDAT
section 0x1 associated with following section 0x15"), so the census reads base's emulated map for the original's
order, as the names are the same. And `build.py --link-only --link7` copies build/src back from the compile cache, so
swapping objects into build/src and running it measures main again. pchy's `fm/pchy/kit/l7swap.py` imports tools/build.py
and wraps `build.compile_source` in its own process, so that the swap set's stems get the swapped objects, without
editing tools/ or storing anything in the cache. The exes and the map are put back after each run. Its **control**
swaps main-identical objects through the same path and gives main's numbers exactly (137,827 / 135,819, copies 324,
own 13). Use the same control before trusting any swapped-object image figure.

**Try:** it's the maintainer's decision. It needs a build.py mechanism: per-unit `/FI` and `/Yu` of a second header,
with its `.pch` made by a `/Yc` compile of its own, and tools/ is the maintainer's. cpo4 made it WP1's first lever
(#3751 [7243494047](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7243494047),
[cpo4's journal](../journal/2026-11-28-1800-cpo4-census-by-image-bytes-three-work-packages-and-init-overlays-weaponmodelinfo-h.md)),
and sum12 ranked it first of the open decisions (#3296
[7243038533](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7243038533)). The maintainer's wp1
then built A as a real build.py mechanism in a private copy of the tree (a `SECOND_PCH_UNITS` list, its header made
by `/Yc` of PCH_UNIT, about 30 lines; not landed) and measured it on main 5e7022f14
([wp1's journal](../journal/2026-11-28-1925-wp1-the-precompiled-headers-bounds-no-list-move-and-the-second-pch-built-and-measured-for-a-ruling.md), #4341): copies (seq2)
322 → **298**, own 10 → **9**, `.text` in place 97.57% → 98.06%, objects at address 800 → 809, LINK 7 image 123,044
→ **98,852** bytes differ (patched 121,036 → 95,949), `.bss` the same in all 473 objects, and every gate passes.
Physical gives 10,591 of the 24,192 bytes and font 4,355. Its `count-windows.py` rooms agree with pchy's: carctrl
430050 -32..+3 and AEPedSpeech 4e4840 -32..+29. So the in-process measure and the real mechanism give the same
gain, on two mains.
