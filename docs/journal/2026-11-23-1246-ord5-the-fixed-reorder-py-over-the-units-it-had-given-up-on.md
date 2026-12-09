# 2026-11-23: #3750 (ord5) the fixed reorder.py over the units it had given up on

**Job:** apply rtl2's fixed `tools/reorder.py` (#3927: the file always left as it was or as written, guard renames
against HEAD's object, the splitter ending an `extern "C" { }` block at its brace) where it now finds better orders:
WaterLevel.cpp, Vehicle.cpp, VehicleModelInfo.cpp, the units the splitter fix changes, and ord4's "no order found even
after the hoist" units.

**Base:** f1934ded3. `link7.py --compare`: 620 of 11810 functions out of place in 139 of 470 objects.

**Runs** (`reorder.py SOURCE --hoist --keep-sides --rounds 2 --time 300`, two at a time, `git status` after each):
- WaterLevel.cpp: 4 items gathered, 8 of 55 with them gathered, the data in its order; the model fits (8 waiting on
  their own). Neighbour search 5 predicted, 5 compiled (4 groups moved); the address order fails try-func (3 failed).
  The second round finds nothing more. Written: 8 to 5, no guard renamed.
- Vehicle.cpp: 41 of 172 (ord4's #3924 order), no better order: both searches predict 41, the address order compiles
  to 51. The searches print "a constraint was forced" at slots 130-140.
- VehicleModelInfo.cpp 2 of 78, script5.cpp 2 of 34 (3 waiting on their own), osw.cpp 0 of 88: nothing gathered, no
  better order. The splitter fix changes nothing more here than rtl2's dry runs showed.
- ord4's "no order found even after the hoist" units, all no better order: Ped.cpp 21 (3 items gathered, 20 waiting on
  their own), PedIntelligence.cpp 16, TaskGangs.cpp 14, TaskGoTo.cpp 12 (47 gathered, 14 waiting), Population.cpp 12,
  Object.cpp 10, pickups.cpp 10, TaskFlee.cpp 8, Matrix.cpp 8, taskallocator.cpp 7, TaskCar.cpp 4,
  TaskCarAccessories.cpp 3, Entity.cpp 3, hud.cpp 3, streaming.cpp 3, Events.cpp 23. Count-fragile: EventHandler.cpp
  5, Init_overlay.cpp 2, AEPedSpeechAudioEntity.cpp 5. `git status` clean after each.
- The other 114 units out of place (all but Camera.cpp, cam's 31), the same options: one more order, Placeable.cpp 3
  of 35 to 2 (nothing gathered; the neighbour search moves the CMatrix TransformPoints overload below
  TransformVectors). Every other unit no better order. batextur.c and palquant.c (VC6): with `--hoist` the gathered
  text fails try-func (1 and 13 failed), so the tool leaves the file and doesn't search at all; without `--hoist`
  every candidate fails try-func (2, 8 failed: a callee moved above its caller changes the caller's code, ord4's
  finding), and palquant.c's address order doesn't compile (a forced constraint).
- Count-fragile units without `--keep-sides` (`--hoist --rounds 2`, dry run): EventHandler.cpp 5,
  AEPedSpeechAudioEntity.cpp 5, Init_overlay.cpp 2, train.cpp 1, StencilShadows.cpp 2, streaming.cpp 3 no better.
  carctrl.cpp 19 to 17. `count-windows.py --only carctrl.cpp --shifts -32:31` before and after are the same:
  42f3c0 matches at every shift (-32 +31), 430050 -8 +31 with the same `######..#####..###......####...` pattern,
  so the two functions that cross a side cost nothing. Written.
- After rebasing on 63be73eb9 (#3933 changed TaskPlayer.cpp, TaskPolice.cpp, TaskSecondary.cpp): 7, 3 and 2, no
  better order.

**A bug in #3927's guard rename, fixed here.** WaterLevel.cpp's order renumbers
`?$S15@?1??HandleBeachToysStuff@CWaterLevel@@SAXXZ@4IA` to `?$S17`, but reorder.py reported no rename and build.py
stopped on "?$S15... isn't in a data section". `head_object()` wrote HEAD's text to the file only when it differed
from the text the run started with, and compiled whatever was on disk otherwise. By then the disk has the search's
last candidate (here the address order's, which failed try-func), not the original, and that candidate already has
the new numbering, so the "HEAD" object had `?$S17` and nothing was renamed. It now always writes HEAD's text for the
compile and puts back what was on disk. The dry run on the same text now reports the rename (`?$S15 -> ?$S17`), and
config/data has `?$S17`. Placeable.cpp's and carctrl.cpp's orders rename nothing, the same with the fix. Every order
written with #3927's tool where the best candidate wasn't the last one compiled may have missed a rename the same way;
build.py stops on it, so none can have reached main unnoticed.

**Counts** (`link7.py --compare`): on f1934ded3, 620 of 11810 functions out of place in 139 of 470 objects; on this
branch (rebased on acb188202; #3933 and #3935 change no order), 614 in 139. WaterLevel.cpp 8 to 5, carctrl.cpp 19 to 17,
Placeable.cpp 3 to 2. `.text` objects laid out as the original's 665 of 880, `.rdata` by input section group 279 of
335, `.data` 216 of 217, `.bss` 239 of 241, COMDATs from another object 3 of 16173: the same before and after.

**Learned:**
- With the splitter and the rest of #3927's fixes, reorder.py finds next to nothing more: the units it gave up on are
  held by what it models as functions waiting on their own (pch3's precompiled timing), not by the tool. Of the 139
  objects, three got better, 6 functions.
- `--keep-sides` is worth dropping for a count-fragile unit whose windows are wide: carctrl.cpp's two fragile
  functions don't move by the two functions that change sides. Check the windows before and after.

**What the tool still gets wrong:**
- On RenderWare's VC6 files a callee moved above its caller changes the caller's code. The model doesn't know that, so
  every candidate of batextur.c and palquant.c fails try-func, and with `--hoist` a gathered text that fails stops the
  run before any search.
- The address order is compiled even when a constraint had to be forced (palquant.c's didn't compile); it only costs a
  compile.
