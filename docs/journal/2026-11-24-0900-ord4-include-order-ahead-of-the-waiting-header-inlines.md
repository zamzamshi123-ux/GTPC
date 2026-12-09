# 2026-11-24: #3750 (ord4) include order: the unit's own IL ahead of the header inline that waits

**Asked:** the fourth pass on function order, under the maintainer's rule that right bytes and readable code are
enough (a source arrangement no longer has to be proven original). Largest objects first: TaskAttack.cpp 40,
player.cpp 12, Collision.cpp 10, pickups.cpp 10, Weapon.cpp 9 and the rest. Mid-task the maintainer ruled that
inlines stay in their own header (no body moved into a .cpp or another header, none defined in a unit or made out of
line). This pass changes nothing of the kind: only include order within a unit and definition order.

**Baseline:** 5f5e18b75 (#4027), `matches`, `link7.py --compare` 529 of 11810 in 131 objects; ord3's `sweep.py` 516
in the game's cl 13 units. Rebased twice onto main (fbe6616d7, then 91a9af109).

## Notes as I go

- *GetPosition without GetTranslate.* ord3's rule has player.cpp waiting because Placeable.h's
  `CPlaceable::GetPosition` calls the precompiled `CMatrix::GetTranslate`. GetPosition written with the member read
  directly gives 612 against 516: player.cpp 12 to 2, but Vehicle.cpp +11, Camera.cpp +14, fx.cpp +11 and 40 more
  units worse. Most units' order is the wait's, so the call stays. (Reverted; the ruling forbids it anyway.)
- *Precompiled list with Maths.h first:* 505 against 501 (Matrix.cpp 12 to 6, TaskGoTo.cpp 12 to 17, Radar.cpp +2).
  Not kept.
- *Include order.* ord3 found that about 85 unused inline bodies of the unit's own ahead of Camera.h free player.cpp.
  The unit's own headers can be that IL: player.cpp with Camera.h after PtrList.h (ahead of World.h, which brings
  Placeable.h in again) gives 1. Pad.h's and the other headers' bodies are parsed before the first header inline
  that calls a matrix.h one.
- *Search.* A scratch `incsearch.py`: each include of the unit's top block moved to the front, the end and next to
  its neighbours, then the three best to every place, compiled in parallel as copies beside the unit, greedy for two
  rounds; then `try-func.py` on the unit, then `reorder.py` over the new emission. 66 units with 2 or more out of place
  were searched; Init_overlay.cpp (123 includes) and the eight after it in the list, and the 50 units with 1, weren't.
- **What try-func doesn't check.** The first search kept moves that put Camera.h after what brings handlingMgr.h in
  (or a header bringing handlingMgr.h ahead of Camera.h) in 10 units. Their six header constants then come out
  1_50, 100_3_6, GA, G_fGravity, GV, MIN, where the original has MIN_HORIZONTAL_ACCEL first (pch4). `try-func` passes
  and `sweep.py`'s `.bss` count says 0, as the constants have no name in the map. A check of every `.bss` symbol's
  name order against main's object catches it. Those 10 units were put back and searched again, rejecting any
  candidate whose `.bss` names come out in another order.
- carctrl.cpp: PedIntelligence.h first gives 12 to 8, but 42f3c0 (count-fragile) then differs. Left as it is.
- After the first rebase AEPedSpeechAudioEntity.cpp's order on main's new text gave LoadAndPlaySpeech 4 bytes off:
  it's left as main has it (5 out of place; 2 with its include and definition orders on the old text).

## Done

21 units, include order and then definition order (`reorder.py`), every `.bss` in main's name order:

| unit | main | now | what moved |
|-|-|-|-|
| TaskAttack.cpp | 40 | 21 | PedGroup.h first; definitions |
| TaskCollisionResponse.cpp | 17 | 4 | TaskAnims.h ahead of TaskCollisionResponse.h; definitions |
| player.cpp | 12 | 1 | Camera.h after PtrList.h |
| pickups.cpp | 10 | 3 | Pad.h first; definitions |
| TaskFlee.cpp | 8 | 0 | TaskFlee.h second; definitions |
| taskallocator.cpp | 7 | 0 | TaskBasic.h first |
| Weapon.cpp | 9 | 3 | PedIntelligence.h first; definitions |
| Ped.cpp | 23 | 18 | Pad.h and Object.h first; definitions |
| Collision.cpp | 10 | 6 | Ped.h first |
| TaskSeekEntity.cpp | 7 | 3 | PedGroup.h first |
| TaskGoTo.cpp | 12 | 9 | ColSphere.h first; definitions |
| EventHandler.cpp | 5 | 2 | Events.h last; definitions |
| PlayerPed.cpp | 6 | 4 | Events.h first; definitions |
| TaskJumpFall.cpp | 6 | 4 | PedGroup.h ahead of TaskJumpFall.h |
| PedGeometryAnalyser.cpp | 4 | 2 | PedGroup.h ahead of Ped.h; definitions |
| script.cpp | 2 | 0 | copped.h first |
| script5.cpp | 2 | 0 | ColPoint.h last |
| Pad.cpp | 2 | 0 | Camera.h last |
| AECollisionAudioEntity.cpp | 2 | 1 | Ped.h first |
| PedIntelligence.cpp | 16 | 15 | Ped.h ahead of PedIntelligence.h |
| TaskCarAccessories.cpp | 3 | 2 | PedGroup.h first |

That's 203 to 98 in these units, by sweep. `link7.py --compare` on the final tree (91a9af109 plus this): 423 of 11810 functions out of place in 125 of 470 objects, against 529 in 131 at 5f5e18b75.

## Learned

- An include order is a free lever for a precompiled-inline wait: whatever header bodies the unit parses before the
  first header inline that calls the precompiled one count as its own IL (ord3's rule), so a non-entity header with
  many bodies (Pad.h, AudioEngine.h, Ped.h's closure without Camera.h's) moved ahead of it frees the waiters.
- `try-func` and `sweep.py`'s `.bss` count miss the header constants' order: compare every `.bss` symbol's name order
  with main's object (scratch `bsscmp.py`) after any include move.
- Moving include lines between slots leaves the comments where they were: a comment saying why an include is placed
  must be moved with it (three were put back above Camera.h by hand, one above ModelInfo.h).

## Next

- The units not searched: Init_overlay.cpp, Physical.cpp, QuadTree.cpp, VehicleModelInfo.cpp, CustomBuildingPipeline,
  BoneNode.cpp, font.cpp, text.cpp, and the 50 units with 1 out of place.
- Searched with no include move that helps: Camera.cpp 31, Events.cpp 15, Vehicle.cpp 15, Matrix.cpp 12 (all four of
  its headers are precompiled), Automobile.cpp 9, World.cpp 8, specialfx.cpp 8, Object.cpp 8, Population.cpp 7,
  TaskPlayer.cpp 7 and the AnimBlend*.cpp files.
- AEPedSpeechAudioEntity.cpp's include move (Ped.h first) on main's new text, with the 4 bytes of LoadAndPlaySpeech
  looked at.
- Scratch: scratchpad/ord4/ (`incsearch.py`, `batch.sh`, `batch2.sh`, `bsscmp.py`, `inccheck.py`, `sweep.py`),
  backed up to ~/.cache/gtasa-maintainer/ord4/.
