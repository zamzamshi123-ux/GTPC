# Static initialisers can be matched and accepted as `_$E<n>`, but the number isn't stable

Folded into docs/decompiling.md#static-initialisers on 2026-11-15.

Family: tools

**Symptom:** the "Game/Static initializers" chunks (#383, `849580`-`854bf0`, and #384, `854bf0`-`857000`) look like they
need tool work, as they're compiler-generated: every file's dynamic initialisers (`.text$yc`) and the `atexit` functions
they register (`.text$yd`), linked one after another at the end of `.text`. The original's `.CRT$XCU` table
(`___xc_a`..`___xc_z` in `asm/data/008a4000_xc_a.asm`, 1667 entries) points at them in strictly ascending address order, so
the initialisers are in object link order, each file's together, with no reordering by the linker. `cl` puts each
initialiser in a `.text$yc` section of its own, as a static function `_$E<n>`, and the destructor thunk it hands to
`atexit` is `_$E<n+1>` in `.text$yd`.

**Try:** `try-func.py src/<unit> <address> --symbol '_$E<n>'`, with `n` from `llvm-objdump -t build/src/<unit>.obj`, for a
file whose globals are already defined in `src/`. It works with the tools as they are. `CTimeCycle::m_BelowHorizonGrey`
(`84e7b0`, `_$E7`), the two `CWeather` copies after it (`84e7e0` `_$E12`, `84e7f0` `_$E14`) and Events.cpp's two
`__vector_constructor` calls (`84ba30` `_$E1`, `84ba60` `_$E4`) matched and were accepted; `--accept` writes
`config/labels` rows for the asm label (`sub_84e7b0,__placed_f84e7b0,0`), which is how the asm's `.CRT$XCU` table reaches
the compiled code, and an alias for the `.text$yd` thunk (`__local_src_Game_Core_TimeCycle__$E8,nullsub_129`). The build's
own `.CRT$XCU` goes to `.unused`, and `build.py`, `try-func.py --all`, `build.py --nonmatching` all passed. The `.text$yd`
thunks match the same way (`_$E8` at `8564b0`). But the number counts every dynamic initialiser in the file, those from
headers included: adding one anywhere above renumbers all the rest, and a row then names another function (`build.py`
stops with `_$E7 isn't in ...: cl drops a static function nothing here calls`, or doesn't match). So accept them a file at a
time, after its globals have settled, and say so in the PR.

## What's in the range

Of #383's 1455 functions, 1262 (87%) and of #384's 308, 140 are one block of six float initialisers that 285 files repeat,
each storing into the file's own `.bss`: `fld [0.005]; fmul [1/16]` (Android's `MIN_HORIZONTAL_ACCEL`, from
`MAX_HORIZ_MOUSE_ACCEL / 16.0f`; Camera.h's DWARF comment), then in 230 files `1.0f / 50.0f`, `100.0f / 3.6f`,
`1.0f / (50.0f * 50.0f)` (`GAME_ACCELERATION_CONST`), that times 10 (`G_fGravity`) and `0.277778f / 50.0f`
(`GAME_VELOCITY_CONST`, handlingMgr.h's DWARF comment). `0.005`, `50` and `3.6` are each file's own `const float`s in its
`.rdata`; `1/16`, `1`, `100`, `10` and `0.277778` are shared `__real@` constants. So the header had `const float`s defined
from other `const float`s, which `cl` 13 doesn't fold. In TimeCycle.cpp, these six, written that way under placeholder
names after the includes, all matched (`84e6f0`-`84e790`, `_$E1`..`_$E11`), and the rest of the file renumbered. Android
names only four of them, and none of the `50` and `3.6` constants.

The rest of `.text$yc` (it ends at `855fe0`, 1615 functions) is the files' own globals: 107 constructor-plus-`atexit`
calls (`CColModel`, `CRGBA`, `CStore<>`, `__vector_constructor` for arrays), 8 constructors as a tail call (`mov ecx,
offset X; jmp CFoo::CFoo`, no destructor), 24 `atexit`-only registrations (trivial constructor, real destructor), 15 plain
stores (`mov ax, [CWeather::OldWeatherType]; mov [unk_b7cb20], ax`), 45 other float initialisers (`1.2f - 0.8f`, an
`fild` and `__ftol2` for `CPostEffects::m_HeatHazeFXScanSizeX`), 13 loops or longer bodies (the `cTransmission` array) and
one `rep stosd` (`_PlayerClothes`). `.text$yd` (`855ff0` to the end, 148) is 77 `mov ecx, offset X; jmp ~X` thunks, 46
longer bodies (`__vector_destructor`, the octree pool's) and 23 bare `ret`s. Each belongs to the file whose `.bss` holds the
global (TimeCycle's six header copies are at `b7c488`, between `CTimeCycle::m_bExtraColourOn` and `m_CurrentColours`), so
the chunk is really a slice of every file.

## What the tools would need

Nothing to place or order them: each compiled `_$E` section goes to its asm address like any function, and the asm's table
stays. What's missing is a stable name. A `config/matched` symbol that `build.py` and `try-func.py` resolve by what the
initialiser does, say `_$E[?m_BelowHorizonGrey@CTimeCycle@@2VCRGBA@@A]` for the `.text$yc` function whose first data
relocation is that global, and the `.text$yd` function it hands to `atexit` by the same key, would survive renumbering.
Until then, a header gaining the six `const float`s above (which could also replace Frontend.cpp's
`extern float MIN_HORIZONTAL_ACCEL` and handlingMgr.cpp's `static float GAME_ACCELERATION_CONST`) breaks every accepted
`_$E` row in the files that include it.

**Since 2026-11-09:** they have that stable name, `_$E[global]` and `_$Ed[global]`, and the five rows above are recorded
by it ([Static initialisers](../decompiling.md#static-initialisers)). A header gaining the six `const float`s now only
renumbers `_$E<n>`, which no row uses.
The header now has them (#383's pilot): see docs/symptoms/2026-11-09-0202-header-constants-two-headers.md, and for the
guard words that renumber with them, docs/symptoms/2026-11-09-0202-guard-words-renumber-with-initialisers.md.
