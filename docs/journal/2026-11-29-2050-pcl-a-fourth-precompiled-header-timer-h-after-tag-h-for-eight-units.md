# 2026-11-29: #3751 (pcl) a fourth precompiled header, precompiled.h's with Timer.h after tag.h, for eight units

**Asked (maintainer, cpo8's WP-T, #3751 [7261371120](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7261371120)):**
build `pcg`'s 4th precompiled header (Timer.h after tag.h), offered to pcg first, and land the best measured unit set
under the user's standing approval for precompiled-header list changes (measured better, `.bss` unchanged, count
windows intact, each unit listed with its evidence).

**Answer:** landed for 8 units. On main 24baa5833 (after #4390, #4394 and #4395):

| | main | this PR |
|-|-|-|
| build, ld relink | matches | matches |
| copies out of order (seq2) | 170 in 52 objects | **154** in 48 |
| own functions out of place | 0 | 0 |
| LINK 7 image, compact / patched | 23,030 / 21,607 | **21,304 / 19,873** (-1,726 / -1,734) |
| `.text` in place | 99.60% | 99.63% |
| `.rdata`, `.data` in place; symbol layout | 100%; .rdata 331/331, .data 217/217, .bss 240/240 | the same |
| bssdump | | 0 of 473 objects differ |
| carai 41da30 (the one count-fragile function in the 8 units) | | matches -4..+4 (all of `--shifts -4:4`) |

Per unit (copies out of order, precompiled.h's → the 4th header's): AnimManager 14 → 8, script 10 → 8, script12 5 → 3,
carai 3 → 2, cheat 2 → 0, AERadioTrackManager, AEStaticChannel_PC (its `??_G`, cpo8's no-form row) and record 1 → 0.
No other object's copies change. The other fragile units aren't on the list, so their compiles are main's.

## Done

- pcg didn't answer the offer (#3751 [7261648977](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7261648977),
  19:54Z) in 30 minutes, so I built it.
- **src/Game/precompiled_tlate.h**: precompiled.h's include list with `Timer.h` moved from first to right after `tag.h`.
  Nothing ahead of tag.h includes Timer.h, so the move is real. If precompiled.h's list changes, this one has to follow.
- **tools/build.py**: `TLATE_PCH_HEADER` and `TLATE_PCH_UNITS`, a branch in `second_pch_header`, as #4346/#4363 did.
- **A fix to the second headers' cache key.** `empty_pch_digest` hashed only the header's text, so a change to a header
  that precompiled_maths.h (or now precompiled_tlate.h) includes didn't make a new `.pch`, and the units under it would
  have been compiled against the stale one. It now adds what the header's includes reach, as `pch_digest` does. The
  empty header includes nothing, so its key is unchanged. The maths units recompile once.
- **tools/gen-ide.py**: the 4th header's through name and unit in `SECOND_PCHS`; ide/ regenerated
  (ide/vs2002/precompiled_tlate.cpp is new).

### The unit sets measured

Full builds with cpo8's kit (seq2, `link7.py --compare`, `--link-only --link7` + imgattr2 against the real patched exe
after the ld relink, bssdump). The first three were on 195915a32 (173 copies, 23,258 / 21,835), before main moved:

| set | units | copies | image compact / patched |
|-|-|-|-|
| A (pcg's GOOD 7) | 7 | 159 (-14) | 22,045 / 20,622 (-1,213) |
| C2 (every main-.pch unit linked before Core.obj's Camera, but script8) | 116 | 157 (-16) | 21,607 / 20,176 (-1,659) |
| **A + script12** | 8 | 157 (-16) | **21,527 / 20,096 (-1,739)** |

C2's gain over A is all script12's (its two CCamera copies, -526 bytes there). Its other 108 units cost 80 bytes
(streaming +69, AEAudioEnvironment +23, Events +16, less elsewhere), so A + script12 is the best set measured. pcg's
note stands: the folder rule reads more like a project setting, but nothing proves the original had one, and it's worse.
On 24baa5833, A + script12 gives the numbers in the table above.

script12's `.rdata` (`__real@` constants) order changes under the 4th header, as pcg saw, but every `.rdata` object is
still at its address and bssdump finds nothing.

## Learned

- A second header's `.pch` is keyed by its text alone until this fix: any experiment that edits a header under
  precompiled_maths.h had to make sure build/pch's maths `.pch` was remade by hand.
- The census rows pchz also claims (Events, Heli) don't move under the 4th header; pchz's measurements are next.
