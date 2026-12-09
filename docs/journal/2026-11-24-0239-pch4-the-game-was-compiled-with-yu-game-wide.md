# 2026-11-24: #3750 (pch4) the game was compiled with a precompiled header, game-wide

**Asked:** the maintainer asked whether the original game was built with a precompiled header at all. The answer has to
be for the whole game, one setting. Measure the whole game with the current header, with none, and with a smaller list,
and weigh the function order, the `.bss`, the inline copies and what stops matching.

**Baseline:** 304c95434, `matches`. `link7.py --compare` gives 529 of 11810 functions out of place in 131 of 470
objects. ord3's `sweep.py` gives 516 in the game's 366 cl 13 units.

## Done

- **Settings.** All of them were compiled through build.py's own hooks, with no per-file setting:
  - *main*: today's `src/Game/precompiled.h`.
  - *nopch*: `GTASA_PCH=0`. Five units only compile with the header's includes (AEDataStream.cpp and Profile.cpp need
    `MIN`/`MAX`, AEWaveDecoder.cpp `UInt32`, hud.cpp `RwBool`, cranes.cpp `CEntity`). For this measurement each got
    the include it needs, then they were reverted.
  - *fi*: no `/Yu`, but the same header text given by `/FI`.
  - *empty*: `/Yu` of an empty header, the build before 2026-11-20.
  - *small*: `/Yu` of Timer.h, Clock.h, FileMgr.h, Draw.h, Streaming.h and shopping.h only, the class headers that
    don't reach `<math.h>`.
- **The original's `.bss`, symbol by symbol.** The build matches, so each matched function's DIR32 relocations, read
  back from the original exe, give the original's address of every `.bss` symbol a unit's code touches, its statics
  included. That's 3649 symbols in the 366 units. The map names only 1832 of them (scratch `origbss.py`).
- A scratch Clock-like unit tells the compiler flags apart: 12 statics and globals defined interleaved.

## Learned

| setting | functions out of place (sweep) | `.bss` symbols out of place (of 3649) | the six header constants in the original's order (of 230 units) | inline copies out of place (of 5021) | `try-func.py --all` |
|-|-|-|-|-|-|
| main | 516 | 40 in 11 units | 229 | 1114 | 0 failed |
| small | 562 | 70 in 21 units | 229 | 1086 | not run |
| empty | 559 (≤ 497 with better orders) | 85 in 25 units | 229 | 1068 | 4 failed: 41da30, 51a740, 51b120, 5f8180 |
| fi | 559 | 1521 in 267 units | 1 | 1068 | not run |
| nopch | 559 (≤ 497) | 1521 in 267 units | 1 | 1068 | 6 failed: the four, 52fe10, 55a780 |

- **Only `/Yu` reverses the chain.** In the scratch unit, `/Yu` of an empty header gives the statics in reverse
  definition order, with or without `/Zi`. No precompiled header, `/Zi`, `/Z7`, `/Gm /Zi`, `/FD`, `/YX` (run three
  times, so its `.pch` was made and then used), `/Od` and `/FI` of an empty header all give the same bucket order.
  `/ZI` doesn't compile under `/O2`. So no other flag explains the reversed orders, and *fi* = *nopch*: what counts is
  the precompiling, not the text.
- **`/Yu` decides the `.bss` and nothing else.** *nopch* and *empty* give the same function order in all 366 units,
  and the same inline-copy order. The function-order effects belong to the header's content: precompiled inlines that
  hold their callers (ord3). They don't depend on whether there was a precompiled header.
- **The `.bss` says `/Yu`, game-wide.** Without it, 1521 of 3649 symbols are out of place in 267 units. With it,
  85 are out of place with an empty header and 40 with the list. With no precompiled header the order comes from the
  names' buckets, so no definition order can repair those 267 units. With `/Yu` it follows the definitions, and in
  Clock.cpp and gamelogic.cpp those are Android's definitions reversed. Where `/Yu` has the most to explain, all of
  these are 0 or near it with `/Yu` and far off without it:

  | unit | symbols | `/Yu` out of place | without it |
  |-|-|-|-|
  | replay.cpp | 69 | 4 | 52 |
  | streaming.cpp | 57 | 2 | 36 |
  | specialfx.cpp | 43 | 2 | 30 |
  | weather.cpp | 55 | 0 | 29 |
  | osw.cpp | 46 | 0 | 28 |
  | Timer.cpp | 24 | 0 | 17 |
- **The header constants say `/Yu` in 229 of 230 units.** 230 units have at least two of Camera.h's and
  handlingMgr.h's six dynamically initialised constants, at addresses read from the original exe. Under `/Yu` they come
  in include order: MIN, 1_50, 100_3_6, GA, G_fGravity, GV in 225 units, with the 4 others in their own include orders.
  Without `/Yu` every unit gets the same order, GA, MIN, 1_50, 100_3_6, GV, G_fGravity, from the names alone. The
  original has the `/Yu` order in 229 units. The one exception is **event.cpp** (lnk8's finding, c8cdcc-c8cde0), which
  has exactly the no-`/Yu` order.
  - *event.cpp's other options under `/Yu`.* With handlingMgr.h included ahead of Camera.h, it comes out 1_50,
    100_3_6, GA, G, GV, MIN. With both headers precompiled, none of the six is in its `.bss`, because it reads none of
    them. No include order gives GA first and GV before G.
  - *Its `.bss`.* It holds only those six of ours, so nothing else in the unit can confirm it either way.
  - *What it suggests.* The original's event.obj was compiled without the precompiled header. It's the skeleton's event
    handler (RsEventStatus, skeleton.h) in win/. osw.cpp is in win/ too, and its 46 symbols do say `/Yu`.
  - That's one object in 366, and the build won't get a per-file setting for it.
- **The function order says less about the content, and nothing about `/Yu`.** *empty* comes out at 559 as the
  sources are, but the sources were ordered under the list. `reorder.py --dry-run` under *empty*, with try-func's
  answer ignored since the count-fragile units can't match there (scratch `reorder-any.py`), was run on 23 of the 53
  units that come out worse without the list (Camera.cpp's result didn't parse). Those 23 go from 174 to 112. The main
  reductions are:

  | unit | as the sources are | best order found |
  |-|-|-|
  | fx.cpp | 11 | 3 |
  | Placeable.cpp | 12 | 2 |
  | TaskPlayer.cpp | 10 | 2 |
  | carai.cpp | 6 | 0 |
  | weather.cpp | 5 | 1 |
  | clouds.cpp | 4 | 0 |
  | AEPedAudioEntity.cpp | 4 | 0 |

  That's ≤ 497 for the game, against main's 516. ord2 had already tried the units the list holds back:
  player.cpp 12, TaskAttack.cpp 40, pickups.cpp 10, Collision.cpp 10, Weapon.cpp 9, TaskSeekEntity.cpp 7 and the
  AnimBlend*.cpp files have no better order under it. Without precompiled inlines they're at 1, 32, 6, 6, 5, 3 and 0.
  So the function order would rather have fewer precompiled inlines than ours, while the `.bss` wants the list's
  headers precompiled. That tension is about content, as ord3 found: the original's units parsed more of their own IL
  ahead of the waits.
- **Inline copies:** weak. *empty* and *nopch* have 46 fewer out of place than main, in 52 units, both ways (carctrl.cpp
  37 to 29, entryexits.cpp 14 to 9; Placeable.cpp 1 to 5, setpieces.cpp 4 to 8).

## Decided

- **The game was compiled with `/Yu`, one setting for every cl 13 unit, and the build keeps it.** Confidence is high.
  The `.bss` order follows the definitions in 365 of the 366 units, and the reversed chain comes only from `/Yu`. The
  header constants fit `/Yu` in 229 of 230 units. Nothing in the function order or the copies depends on `/Yu` at all.
  - *Against it:* only event.cpp's six constants. They fit a single object built without it, not a game without one.
- **What it held stays as it is.** The `.bss` speaks for the list (40 against 85 with an empty header, and 70 with the
  class headers alone). The function order speaks for less held back (≤ 497 against 516). Neither can show that a
  different list is better, so nothing is switched, and there's nothing to pay for.

## Next

- The units held back under the list (player.cpp, TaskAttack.cpp, Collision.cpp, pickups.cpp, Weapon.cpp, the
  AnimBlend*.cpp files) stay ord3's lead: find the IL the original's unit had ahead of the wait.
- event.cpp's six constants stay where config/aliases puts them (lnk8).
- Scratch: scratchpad/pch4/ (`origbss.py`, `hc2.py`, `perunit.py`, `sweep2.py`, `reorder-any.py`), backed up to
  ~/.cache/gtasa-maintainer/pch4/.
