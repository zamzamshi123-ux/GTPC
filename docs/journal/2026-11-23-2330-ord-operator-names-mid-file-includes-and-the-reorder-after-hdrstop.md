# 2026-11-23: #3750 (ord) operator names, mid-file includes and a reorder sweep after hdrstop

**Asked:** the functions still out of place after #3905 (`#pragma hdrstop`), grouped by cause, and the biggest groups
fixed by source moves that keep every gate.

**Baseline** (d2eb199e5, built in this worktree, `matches`): `link7.py --compare` 611 of 11810 functions out of place in
138 objects.

## Notes as I go

- *Sweep under hdrstop.* `reorder.py --hoist --keep-sides --time 120` over the 121 units left (cpy2's and the open
  pull requests' files aside: AEPCBankLoader, carai, replay, PedGroup, Frontend, TaskAttack, WaterLevel, Automobile,
  PlayerPed, Shadows, sprite2d, carctrl, pathfind, Camera, Renderer, hud, specialfx, DamageMgr, handlingMgr, and the
  VC6 files batextur.c and palquant.c). Only AudioEngineInit_overlay.cpp got better (4 to 1): #3905's timing opened
  nothing else.
- *Mid-file includes block the search.* reorder.py doesn't move a function past an `#include`. Vehicle.cpp had six
  in the middle (Boat.h, Floater.h, WaterLevel.h twice, Bike.h, skidmarks.h, TimeCycle.h); with them moved up to the
  file's own list (no byte or count change on its own: 41 still), reorder.py takes Vehicle.cpp from 41 to 18.
  WeaponEffects.cpp's eleven mid-file includes moved up give 3 to 1 with no reorder at all (the unit's own IL ahead of
  Init grows, so the precompiled CVector constructor is there when Init comes). Population.cpp's one (WaterLevel.h)
  changes nothing. replay.cpp has five, left to cpy2 (ScaleAllForced).
- *MemoryMgr.cpp.* fuckoff, nullsub_470 and nullsub_471 are the original's first three functions (72f380-72f3a0) but
  were defined last, after their `#include <windows.h>`, which can't come earlier as long as winbase.h's `MoveMemory`
  macro renames CMemoryMgr::MoveMemory. With the include and the three ahead of Init, and `#undef MoveMemory` after
  the include: 3 to 0.
- *A reorder.py bug: operator names.* `function_name` took a definition's last word before `(`, so `void
  CEvent::operator delete(void *)` was a free function named `delete`, and every function that says `delete` had to
  stay below it ("a free function with no prototype comes before its users"). Events.cpp's CInformFriendsEvent::Flush,
  CInformGroupEvent::Flush and CEventEditableResponse::InformVehicleOccupants (the original's 4ac0f0, 4ac370, 4ac4a0)
  were pinned below CEvent::operator delete (4b5630), and their callers waited for them. Fixed: an operator's name
  is its qualified `X::operator ...`. Events.cpp 23 to 15.
- *A second reorder.py over-constraint: header prototypes.* "A free function with no prototype comes before its
  users" only looked for prototypes in the unit's own text, so a free function its headers declare (Ped.h's
  IsPedPointerValid and IsPedPointerValid_NotInWorld, the original's 5e8a30 and 5e7b30) still pinned every user
  below it, and the hoist wouldn't gather an item that named one. reorder.py now reads the free-function declarations
  (at the start of a line, so not a class's members) of every header the unit's quoted includes reach and of the
  precompiled header, and lets those functions' users go above them.
- With the operator fix (the prototype one came in while this ran, so Vehicle.cpp, last, had both): Object.cpp 10 to 8, Vehicle.cpp 18 to 15, Ped.cpp 21 to 20.
  PedIntelligence.cpp, QuadTree.cpp, Dummy.cpp, taskallocator.cpp, Route.cpp and fxSystem.cpp: no better order.
- With both fixes, the same `--hoist --keep-sides --time 120` sweep over the 121 units again: Dummy.cpp 1 to 0; every
  other unit as before. So the two over-constraints mattered where a held function's callers sat below an operator
  or a header-declared free function; elsewhere what's left waits for a precompiled inline (pch3).

## Done

- tools/reorder.py: an operator's name is all of it; free functions the unit's headers declare have a prototype.
  docs/decompiling.md (kind 1) says both, and that a mid-file `#include` has to go up first.
- Vehicle.cpp: its six mid-file includes up with the others, then reorder.py (41 to 18, and 15 once reorder.py had the two fixes above).
- WeaponEffects.cpp: its mid-file includes up with the others (3 to 1). MemoryMgr.cpp: windows.h and the three
  placeholder functions ahead of Init, `#undef MoveMemory` (3 to 0).
- reorder.py's orders for Events.cpp (23 to 15), Object.cpp (10 to 8), Ped.cpp (21 to 20), Dummy.cpp (1 to 0) and
  AudioEngineInit_overlay.cpp (4 to 1). No guard row was renamed: none of the moves renumbered a function-static guard.

## Measured

`link7.py --compare`: 611 of 11810 functions out of place in 138 objects (d2eb199e5) to 565 in 136. `.rdata` objects
laid out as the original's 279 to 280 of 335; `.data` 216 of 217 and `.bss` 239 of 241 unchanged; COMDATs from a
misplaced run 2 of 16173 both times.

Gates on the branch: build.py `matches` (23343eaae1b8ec10, the patched exe's sha256 equal to
config/gta_sa_patched.sha256), try-func --all 0 failed, `--nonmatching --link-only` built, check-relocation 0 bytes
differ with no pointer to explain them, `link7.py --nonmatching --check` exit 0, gen-ide.py --check exit 0,
check-build-tools 0 problems. None of the units touched has a count-fragile function.

## Left

- Not swept, for other work in them: cpy2's files (replay.cpp with its five mid-file includes, Automobile.cpp,
  WaterLevel.cpp, PlayerPed.cpp, TaskAttack.cpp, carai.cpp, PedGroup.cpp, Frontend.cpp, AEPCBankLoader.cpp, Shadows.cpp,
  sprite2d.cpp) and the files of open pull requests #3985 and #3989 (carctrl.cpp, pathfind.cpp, Camera.cpp,
  Renderer.cpp, hud.cpp, specialfx.cpp).
- After this branch was opened, the same sweep (with both fixes) over the files #3985 and #3989 had held back,
  now on main: Camera.cpp (31, `--time 300`), carctrl.cpp 17, TaskCollisionResponse.cpp 17, specialfx.cpp 8,
  pathfind.cpp 6, Renderer.cpp 4 and hud.cpp 3 find no better order. A `--dry-run` of cpy2's TaskAttack.cpp (40),
  Automobile.cpp (10), PlayerPed.cpp (6) and WaterLevel.cpp (5) finds none either, nor does replay.cpp (5) with its
  five mid-file includes moved up, so nothing there waits for cpy2.
- Tried and dropped: Maths.h, Vector.h, Vector2D.h and matrix.h first in the precompiled header (GTASA_PCH_FILE,
  scratch). The bytes still match, but main goes from 611 to 653 out of place. PedIntelligence.cpp's seven
  scanner GetTimer inlines moved ahead of its first function change nothing (16). A compile search that puts each
  other function with a `delete` (one the original has later) just ahead of a held function with a `delete`, the
  0709 symptom's fix, finds nothing in TaskGoTo.cpp, TaskCar.cpp, TaskPolice.cpp or taskallocator.cpp.
- **What's left, by cause** (565 on this branch). Summed over the swept units, reorder.py's model counts 441 functions
  that wait on their own (the lesser of "waiting on their own" and "out of place now" for each unit), out of the 505
  it counts out of place there. Those 441 are the precompiled header's timing (pch3), with a few
  first-delete and class-template waits. About 64 are where the model and the compiles disagree and no order is found
  (Population.cpp, pickups.cpp, TaskBasic.cpp, TaskFlee.cpp, taskallocator.cpp, Vehicle.cpp's last 15). RenderWare's
  VC6 files have 13 (baimage.c 5, batextur.c 3, palquant.c 3, bageomet.c 2), where moving a callee changes its
  callers' bytes. cpy2's files have 68, TaskAttack.cpp's 40 among them, with no better order (above).
- Everything else reorder.py finds no better order for. Its model says most of those functions wait on their own,
  and the ones checked (TaskCollisionResponse.cpp's batch at 105-111 of 133, taskallocator.cpp's AllocateTasks chain
  on CTaskTimer and CTimer) come out right after the precompiled maths and timer inlines arrive: pch3's timing.

## Learned

- When reorder.py says "no better order" and the model predicts the current count, check the constraints before the
  model: `dbg`-style, print each held group's `lowest` and `after`. Events.cpp's held Flush functions had `after =
  {operator delete}`, a constraint no compile needed.
- A mid-file `#include` is a wall for every function below it. Move it up first, measure (often no change), then
  reorder.
