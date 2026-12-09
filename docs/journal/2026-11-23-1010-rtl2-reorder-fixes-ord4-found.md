# 2026-11-23: #3750 (rtl2) reorder.py: the three problems ord4's sweep found

**Job:** fix what ord4 (#3924, #3926) found wrong with `tools/reorder.py`: `--hoist` leaving its gathered text in the
file, the guard rename missing renumbered statics, and script5.cpp, where the splitter finds no function. Only
tools/reorder.py and docs change.

**1. The file is always left as it was or with the order written.** With `--hoist`, each candidate's compile put back
`text`, the gathered text, not the file's own, so a run that found nothing left the gathered text behind
(Init_overlay.cpp, Ped.cpp, PedIntelligence.cpp, TaskGangs.cpp). Without `--dry-run`, #3923's reorder.py on
Init_overlay.cpp (`--hoist --keep-sides`) took the file from sha256 091b2539... to b6ccbf7f... and printed *no better
order found*. Now `reorder()` holds the text the file is to end with (the original, unless an order is written) and
writes it in a `finally`, whatever was raised. It then reads the file back and raises if the file isn't that text. On
Init_overlay.cpp and TaskGangs.cpp (`--hoist --keep-sides`, no `--dry-run`): no better order (2 and 14), and the
same sha256 before and after.

**2. The guard rename compares HEAD's object.** The old rename looked for config/'s names in the object of the text
on disk, compiled with /Zd. In ord4's sweep 3, the text on disk was already hoisted. A hoist alone renumbers a guard,
so the old object had the new name already, config/'s name wasn't in it, and that row was skipped. Now `renames()`
gets the object of `git show HEAD:SOURCE` (the on-disk text if git has none), compiled as the build does: config/
has HEAD's names. A scope's guards are paired between the two objects in their numbers' order, so a chain (?$S16 to
?$S17 and ?$S17 to ?$S18) comes out whole. `rename_rows` renames through placeholders, as cam's apply.py did. If a
name isn't a guard and is gone from the new object, or a scope has a different number of guards in the two
objects, it raises, and the file is put back.

Tested on a temporary branch with 86faf452f's (#3924's parent) Bike.cpp, Floater.cpp, Automobile.cpp and their
config/data at HEAD. The hoisted text was on disk (ord4's case), and the new object was #3924's text:
- Bike.cpp: the old rename finds nothing. The new one finds `?$S15@?9??ProcessEntityCollision@CBike@@...` to
  `?$S25`, the name #3924 put in config/data. End to end, `reorder.py` on the hoisted text (no `--hoist`) went 2 to 1
  and renamed the same row. The old tool's dry run, on the same text, gets the same 2 to 1 and reports no rename,
  which is the case where build.py stopped for ord4.
- Automobile.cpp: the old rename finds nothing. The new one finds `?$S17@?1??RcbanditCheck1CarWheels@...` to
  `?$S27`, #3924's.
- Floater.cpp: both find `?$S13@?1??SimpleSumBuoyancyData@...` to `?$S16`, #3924's. This hoist doesn't
  renumber it. reorder.py's own order for Floater.cpp (0 out of place) keeps `?$S13`, so there is nothing to rename.
- With `renames` forced to raise (a non-guard name gone), Floater.cpp was left as the text it started from.

**3. The splitter: an `extern "C" { }` block ends at its brace.** `items()` took `extern "C" {` (and `namespace`)
as a non-function item, but ended every non-function item at a `;`. No `;` follows the block's `}`, so the item
went on to the next `;` at file level. In script5.cpp the block (DbgLineColour, line 39) comes just before the
functions, and nothing at file level after it ends in `;`. The whole file from there on was one item, so the
splitter found 0 functions and cam's hoist stopped with StopIteration. Now such a block ends at its `}`. Over all
467 files in src/, compared with #3923's splitter:
- script5.cpp: 0 functions found, now 34.
- WaterLevel.cpp: 30, now 58. Its third `extern "C"` block (AlphaSecond and the others, line 72) runs into the
  functions in the same way. This is probably why ord4 found "the model doesn't fit" there (8 compiled, the model
  reads 1).
- osw.cpp: the same functions. Its three blocks are now items of their own, not joined to the declaration after
  them.
- Every other file splits the same as before.

**Dry runs** (on b642b47d3; `git status` clean after each):
- script5.cpp: 2 of 34 functions out of place. The model fits, with 3 waiting on their own. No better order, with or
  without `--hoist --keep-sides` (0 items to gather).
- WaterLevel.cpp: 8 of 55 out of place. The model fits now. Plain, it would go to 6 (neighbour search). With
  `--hoist --keep-sides` (4 items gathered, data in its order), to 5. The address order fails try-func (3 failed).
  Not written: that's for the next sweep.
- `--hoist --keep-sides --dry-run`, #3923's tool and this one side by side: VehicleModelInfo.cpp 2 of 78,
  Shadows.cpp 1 of 37, entryexits.cpp 1 of 37, osw.cpp 0 of 88, hud.cpp 3 of 40, Bike.cpp 1 of 44 and pickups.cpp
  10 of 50. Both tools give the same result for each, and every file has the same sha256 after.

**Next:** WaterLevel.cpp and script5.cpp are back in reorder.py's reach (see the dry runs). Ped.cpp, PedIntelligence.cpp
and the other "no better order" units can be run again without checking `git status` after.
