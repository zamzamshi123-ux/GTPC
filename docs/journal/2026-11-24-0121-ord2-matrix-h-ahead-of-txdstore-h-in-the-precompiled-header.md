# 2026-11-24: #3750 (ord2) matrix.h ahead of TxdStore.h in the precompiled header

**Asked:** the second pass on the 565 functions out of place after #3997: what the original's precompiled header held
and in what order, measured on the functions that wait for a precompiled inline (about 441 by ord's split), and why
reorder.py's model and the compiles disagree on the rest (Population.cpp, pickups.cpp, TaskBasic.cpp, TaskFlee.cpp,
taskallocator.cpp, Vehicle.cpp).

**Baseline** (c23477108, then 16d402297 after cpy4's #4009, both built in this worktree, `matches`): `link7.py
--compare` 565 of 11810 functions out of place in 136 objects. pch3's `sweep.py` (every game cl 13 unit compiled under
a candidate list given by `GTASA_PCH_FILE`, its own functions out of place as link7 counts them, and its `.bss`)
counts 552 in the game's units (the other 13 are RenderWare's VC6 files).

## Notes as I go

- *Which header makes a unit wait.* For a few units with waits (player.cpp 12, Matrix.cpp 8, Collision.cpp 10,
  TaskBasic.cpp 8, Population.cpp 12), compiled with one header precompiled at a time:
  - no precompiled header: player.cpp 1 (its source order is the original's), Matrix.cpp 2, Collision.cpp 6;
  - each class header alone (Timer.h, Clock.h, FileMgr.h, Draw.h, Streaming.h, AnimManager.h, CutsceneMgr.h,
    Renderer.h, specialfx.h, pointlights.h, weather.h, ...): no wait, as without one;
  - TxdStore.h or tag.h alone: player.cpp 5, Matrix.cpp 10, Collision.cpp 12. It's `<math.h>`, which they reach
    through rwcore.h's rwplcore.h: rwplcore.h alone and math.h alone do the same. Maths.h precompiled as well (before
    or after them) takes it away;
  - matrix.h alone: no wait; matrix.h after Streaming.h and AnimManager.h: player.cpp 12, Matrix.cpp 8. That is the
    list's prefix bisection too: Draw.h 1, TxdStore.h 5, AnimManager.h 2 (Maths.h comes in), and specialfx.h, the
    10th header and the one that brought matrix.h in, 12.
- *Whole-game sweeps of single moves* (plain, before any reorder, against 552): all the maths headers first 594,
  matrix.h first 595, Maths.h first 556, Vector.h before TxdStore.h 551, matrix.h before TxdStore.h 562 (TaskGangs.cpp
  14 to 4, TaskBasic.cpp 8 to 3, but carctrl.cpp 17 to 32, Ped.cpp, Matrix.cpp, Wanted.cpp, Population.cpp worse),
  after it 559, specialfx.h before TxdStore.h 557, AnimManager.h last 553, Streaming.h last 551, both last 562,
  specialfx.h last 578, the four big ones last 578, TxdStore.h last 553, **Timer.h last 597** (TaskBasic.cpp +14,
  messages.cpp +8, TaskCar.cpp +6): Timer.h's accessors first is evidence of its own. `.bss` 2 out of place in every
  one, as now: the `.bss` only says which headers, not their order.
- *The worse units given their own order.* The tree's definition orders were found under today's list, so a plain sweep
  favours it. Each unit worse under matrix.h-before-TxdStore.h, given `reorder.py --dry-run`: carctrl.cpp 32 to 12,
  Population.cpp 15 to 7, Wanted.cpp 5 to 1, Placeable.cpp 4 to 2, PedGeometryAnalyser.cpp 7 to 4, Ped.cpp 25 to 23,
  script11.cpp, accident.cpp, CopPed.cpp and pedplacement.cpp 1 to 0; Matrix.cpp (12), font.cpp (2) and
  CustomRoadsignMgr.cpp (1) find none. With those, 519 against 552.
- Around it (plain): matrix.h after Timer.h, Clock.h or FileMgr.h 563-564; with Streaming.h last 563; Quaternion.h,
  Rect.h or Vector2D.h moved up after it 563, 581, 569. Every count-fragile function matches at a shift of 0
  under it (`count-windows.py --shifts -4:4` with `GTASA_PCH_FILE`): moving a header keeps every unit's symbol count.
- *On the new list* (516 in the sweep): Quaternion.h, AnimManager.h or CutsceneMgr.h after matrix.h, AnimManager.h
  before Streaming.h, Draw.h after matrix.h, Vector2D.h up: 516 to 523, none better; nor CompressedFloat.h anywhere
  (first 558, before matrix.h 532, after it 516). No precompiled header at all is 556 (and 877 `.bss` symbols out of
  place), but player.cpp 1, Matrix.cpp 2, TaskAttack.cpp 32, the AnimBlend*.cpp files 0. Their waits now come with
  AnimManager.h (the prefix up to Streaming.h has player.cpp at 1): Streaming.h's prefix plus CompressedFloat.h alone,
  or AnimBlendAssocGroup.h, Quaternion.h or AnimBlendSequence.h alone, gives player.cpp 11; plus LinkList.h, a scratch
  inline using CVector or CMatrix, the same eight float bodies as CompressedFloat.h without CVector, or rpworld.h,
  doesn't. So a header after the inline does count here, unlike pch3's scratch pair, and which ones isn't a matter of
  their size; I didn't find the rule.
- *reorder.py's model, part 2.* A model where a function waiting on its own comes out partway through the pass, once
  the unit has compiled as much as it had when the object emitted it (pch3's rule), instead of in the later passes:
  it fits TaskBasic.cpp, taskallocator.cpp, Vehicle.cpp and Matrix.cpp, as the current model does, and fits fewer
  others (Population.cpp, pickups.cpp, player.cpp, Collision.cpp, Weapon.cpp, PedIntelligence.cpp, TaskFlee.cpp), and
  with a fallback to the current one finds no better order in any of the ten. The current model fits all six files
  ord named; what's held there waits in the original's place too, before any release could come, so no definition order
  frees it. Not kept.
- Under the new list, `reorder.py --dry-run --hoist --keep-sides --time 60` over the 69 units with 2 or more out of
  place (Camera.cpp, PlayerPed.cpp and replay.cpp, which cpy4 has, and the ones already reordered aside):
  TaskJumpFall.cpp 7 to 6, TaskGangs.cpp 4 to 3, TaskSecondary.cpp 2 to 1, nothing else.

## Done

- src/Game/precompiled.h: matrix.h (and through it rwplcore.h, Vector.h and Maths.h) before TxdStore.h, with a comment
  on why the order matters.
- reorder.py's orders under it: carctrl.cpp, Population.cpp, Wanted.cpp, Placeable.cpp, PedGeometryAnalyser.cpp,
  Ped.cpp, script11.cpp, accident.cpp, CopPed.cpp, pedplacement.cpp, then (`--hoist --keep-sides`) TaskJumpFall.cpp,
  TaskGangs.cpp, TaskSecondary.cpp. No guard row was renamed.
- docs/decompiling.md: the list's order as a lever, with these measurements.

## Measured

`link7.py --compare`: 565 of 11810 functions out of place in 136 objects to 529 in 131. `.rdata` objects laid out as
the original's 279 to 280 of 333; `.data` 215 of 216, `.bss` 239 of 241 and 0 COMDATs from a misplaced run, as main
(16d402297, measured in this worktree).

Rebased on 27423afb7 (lnk7's #4014 and llx's #4013, which touch TaskJumpFall.cpp and TaskSecondary.cpp too): 529 in
131 again. Gates on that tree: build.py `matches` (23343eaae1b8ec10, the patched exe's sha256 equal to
config/gta_sa_patched.sha256), try-func --all 0 failed, `--nonmatching --link-only` built, check-relocation 0 bytes
differ with no pointer to explain them, `link7.py --nonmatching --check` exit 0, gen-ide.py --check exit 0,
check-build-tools 0 problems, and every count-fragile function matches at a shift of 0 in the build.

## Left

- player.cpp 12, Matrix.cpp 12, TaskAttack.cpp 40, Collision.cpp 10, Weapon.cpp 9, pickups.cpp 10, the AnimBlend*.cpp
  files: they wait for something AnimManager.h's closure brings in after matrix.h, and AnimManager.h is in the list by
  the `.bss`. What makes CompressedFloat.h (but not the same bodies without CVector) delay them is the next question.
- Matrix.cpp is 8 to 12 under the new list and no order is found.

## Learned

- Bisect a waiting unit by precompiling one header at a time and then the list's prefixes: it names the header in a few
  compiles, where whole-list sweeps only give totals.
- A plain sweep of a candidate list is biased to today's list, which the definitions were ordered for: give each worse
  unit `reorder.py --dry-run` before judging (here 562 plain was 519).
