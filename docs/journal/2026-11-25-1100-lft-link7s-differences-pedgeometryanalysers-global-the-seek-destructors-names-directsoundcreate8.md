# 2026-11-25: LINK 7.0's differences besides function order: PedGeometryAnalyser.cpp's unread global, the seek calculator destructors' names, DirectSoundCreate8 (lft)

**Done:** on main bf2f6c7ed, `link7.py --emulate-order --emulate-copies --compare` found 0x14 `.text` bytes differing
from 53d591, 1 `.rdata` byte at 8a1f94, and CHeli's `.bss` pair swapped. Broken down by address, the 21 differing
bytes are four things. Three of them are fixed here. The fourth, CHeli's pair, is inl2's #4120 (`= false` on
bHeliControlsCheat, maintainer 2026-11-25), so Heli.cpp isn't touched here. The bytes are the same as before.

| bytes | what | cause | fix |
|-|-|-|-|
| 7 of `.text` (8510fe-85119e) | PedGeometryAnalyser.cpp's startup constants stored 4 bytes low | the original's file has 4 unread bytes at c098b4, ahead of its constants, and config/data/ gave them to PedFight.cpp's row (36 bytes for a 32-byte section) | Android's `int gs_iNumWorldProcessLineOfSightUnCached;` (PedGeometryAnalyser.cpp:36, also in libGTASA's symbols), so the row starts at c098b4 and PedFight's is 32; config/link.txt's entry for the old start goes, as `data-rows.py --grow` does |
| 3 of `.text` (837e3f, 837e5f, 83e28c) | funclets `jmp` to 46a5e0, not 46a610 | the two destructors have the same bytes. config/matched/ named 46a5e0 `~CEntitySeekPosCalculatorStandard` and aliased that name to 46a610. ld follows the alias, but LINK calls the object's own definition | the names swapped (46a610 is `~...Standard`, which the funclets call, and 46a5e0 is the base's, which nothing calls), and the two alias rows dropped (docs/symptoms/2026-11-25-1100) |
| 1 of `.rdata` (8a1f94) | DSOUND's delay-load import by ordinal 1, not 11 | osw.cpp's `checkDirectSound` called `DirectSoundCreate`; the original imports DirectSoundCreate8 (`__imp_DSOUND_11`, config/import-tables.csv) | `LPDIRECTSOUND8` and `DirectSoundCreate8`, with the alias row renamed |
| 10 of `.text` (53d591 on) | pointers to `CHeli::NumberOfSearchLights`/`bHeliControlsCheat` | the `.bss` pair | #4120 |

Without #4120, `--compare` gives `.rdata` 0 bytes differing and `.text` 0xa, all of them pointers to the CHeli pair.
On main 53d738613 (#4120 in) with this, **the whole file after every pass is the compact exe's byte for byte**: every
section 0 bytes differing, the headers too, and the only drift point is 401000's +0. `.bss` is 241 of 241 input section
groups laid out as the original's. The output is the same with and without `--emulate-copies`. What's left for
`link7.py --matching` is what `--emulate-order` stands in for: function order (#3750, 187 of 11735 out of place in 82
objects).

## Learned

- None of the three is the emulation's: each is a source or config difference that ld's script hid (an alias that
  overrides a definition, a data row sized over a gap, an import aliased to another ordinal's thunk).
- `.text`'s 0x14 bytes weren't one item. Each differing byte maps to a dword whose old and new values name the thing.
- Heli.cpp's definition order doesn't decide the pair. Across 8 permutations through bss-order.py, NumberOfSearchLights
  always comes after the other plain globals, because Heli.h's in-class `GetNumberOfHeliSearchLights` reads it
  (docs/symptoms/2026-11-20-0421). With `GTASA_PCH_FILE` holding only Heli.h, main's order is the original's.
  #4120's initialiser takes the other one out of the plain run instead.
- LINK's IAT directory (0x37c against 0x378) is the known count of the last zero (decompiling.md), not a difference.

## Next

- Function order (#3750) is all that's left between `--emulate-order` and `--matching`.
