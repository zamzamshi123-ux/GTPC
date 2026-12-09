# 2026-11-24: #3750 (ord5) include order in the units ord4 didn't search, and carctrl.cpp past its count-fragile function

**Asked:** carry on with ord4's method (#4066) in the units it didn't search: Init_overlay.cpp, Physical.cpp,
QuadTree.cpp, VehicleModelInfo.cpp, CustomBuildingPipeline.cpp, BoneNode.cpp, font.cpp, text.cpp and the units with 1
out of place. Then go back to the ones no include move helped (Camera.cpp, Events.cpp, Vehicle.cpp, Matrix.cpp,
Automobile.cpp, World.cpp, specialfx.cpp, Object.cpp, Population.cpp, TaskPlayer.cpp, the AnimBlend*.cpp files) with
any other allowed lever.

**Baseline:** a91d44008 (#4066 and #4073 in), `matches`, `link7.py --compare` 423 of 11810 functions out of place in 125
objects.

## Notes as I go

- *Search.* ord4's scratch `incsearch.py`, with every candidate's `.bss` symbol names required in main's order, then
  `try-func.py` on the unit and `reorder.py` (ord4's `batch2.sh`), over the 55 units of the game that are out of place,
  not in #4066 and not in ord4's logs. Init_overlay.cpp was in ord4's log already (unchanged at 2). Five units came
  out better and 50 didn't move:
  - Physical.cpp: ColPoint.h first, 2 to 1;
  - script3.cpp: Camera.h last, 1 to 0;
  - AudioEngineInit_overlay.cpp: windows.h ahead of Camera.h, 1 to 0;
  - cargen.cpp: ColModel.h first, 1 to 0;
  - WeaponEffects.cpp: PlayerPed.h first, 1 to 0.

  reorder.py found no better definition order in any of them. The search leaves comments where they were, so the
  comments about Camera.h's constants were put back above Camera.h by hand.
- *Which units an include can help.* A scratch `padsearch.py` puts an include of 100 unused five-statement inline
  bodies after each include line in turn and counts the unit again. That is ord3's test of where more of the unit's own
  IL ahead would free a precompiled wait. No slot changes World.cpp, TaskPlayer.cpp, Population.cpp, specialfx.cpp,
  Object.cpp, Automobile.cpp, Vehicle.cpp, Events.cpp, pathfind.cpp, garages.cpp, replay.cpp, WaterLevel.cpp,
  conversations.cpp, Radar.cpp, Renderer.cpp or TaskCar.cpp (TaskPlayer.cpp gets worse, 7 to 11, with it at the top).
  Their out-of-place functions don't wait on the IL count, so no include order can help them. carctrl.cpp does respond
  (12 to 8 with the pad at the top).
- *carctrl.cpp.* ord4's best (PedIntelligence.h first, 12 to 8) changes count-fragile 42f3c0. A scratch
  `incsearch2.py` checks the best candidates of each round with `try-func.py` and keeps the first that passes. Four
  orders at 8 failed and Pools.h first (10) passed. In the second round four more at 8 failed, and nothing else
  improved on it. reorder.py, with and without `--keep-sides`, finds nothing better than 10. The comment about
  player.h's place after carctrl.h stays between the two.
- *TaskPlayer.cpp.* ProcessPlayerWeapon (6859a0, third in the original) comes out after PlayIdleAnimations. It calls
  nothing of the file, so it waits on an inline. With CTaskSimpleSwim's six small functions moved below
  CTaskSimplePlayerOnFoot::ProcessPed it's still 7: the waiters then come out after them. Not kept.

## Done

Include order only, in six units. Every `.bss` keeps main's name order (ord4's `bsscmp.py`):

| unit | main | now | what moved |
|-|-|-|-|
| carctrl.cpp | 12 | 10 | Pools.h first |
| Physical.cpp | 2 | 1 | ColPoint.h first |
| script3.cpp | 1 | 0 | Camera.h last |
| AudioEngineInit_overlay.cpp | 1 | 0 | windows.h ahead of Camera.h |
| cargen.cpp | 1 | 0 | ColModel.h first |
| WeaponEffects.cpp | 1 | 0 | PlayerPed.h first |

`link7.py --compare`: 416 of 11810 functions out of place in 121 objects, against 423 in 125 on a91d44008.

## Learned

- A pad include after each include line shows which units an include order can help at all. The 16 units ord4's
  search left unchanged give the same count with 100 extra bodies at any place, so their waits aren't the IL-count
  kind. carctrl.cpp's are, so it was worth searching again.
- When a unit's best include order breaks a count-fragile function, the next-best orders can still be kept: check the
  candidates with try-func in score order, not only the best one.

## Left

- The units no include order helps (the 16 above, Camera.cpp, Matrix.cpp, whose four headers are all precompiled, and
  the AnimBlend*.cpp files) need another cause found first. In TaskPlayer.cpp, ProcessPlayerWeapon waits on an inline
  that no amount of IL ahead releases. A class-template or first-delete wait is the next thing to test.
- The 1-out-of-place units the search left unchanged, and QuadTree.cpp (one include), VehicleModelInfo.cpp, font.cpp,
  text.cpp, BoneNode.cpp and CustomBuildingPipeline.cpp at 2: no include move helps any of them.
- Scratch: scratchpad/ord5/ (`incsearch2.py`, `padsearch.py`, `padbatch.sh`, `evalfile.py`), backed up to
  ~/.cache/gtasa-maintainer/ord5/.
