# 2026-11-29: #3751 (wp4) include lines for own-header copies in seven units

**Asked (the maintainer, cpo5's WP4 brief, #3751 7247667882):** for the WP4 units (carctrl, IplStore, Collision,
AnimBlendUpdate, carai, phones, Ped, TaskGoTo, TaskCar, pickups, Heli, script3, script7, TaskAttack, PC_PlantsMgr,
taskallocator, Stats, Entity, PC_GrassRenderer, script10), put each own-header copy in the original's place with an
include line fitted to the original's copy run, `.cpp` files only, no shared header.

**Answer:** 17 copies in seven units. On main 4c3f07902:
- copies out of order (seq2) **217 → 200**, own functions out of place **9 → 9**;
- `.text` in place 0x418a03 → **0x419008** (98.28% → 98.31%), objects at the original's address 814 → **817** of 883;
- LINK 7 image **85,320 → 83,250** bytes differ (patched **83,620 → 81,550**), -2,070;
- `.bss` the same in all 473 objects (bssdump), every function's bytes the same, and the build `matches`.

## What changed, by unit

Each line is a move (or, in script3, an added line) of one include, placed where the original's copy run puts the
header's copies, with a comment giving the addresses (the 12:43Z ruling, as in #4337, #4344, #4345, #4347).

| unit | line | copies | image bytes (imgattr) |
|-|-|-|-|
| carctrl (empty `.pch`) | General.h and Timer.h ahead of Camera.h; TaskGoTo.h after Events.h; CutsceneMgr.h after VehicleModelInfo.h | 11 → 6 | 1,362 → 624 |
| IplStore (empty `.pch`) | Streaming.h between script.h and Ped.h | 9 → 4 | 381 → 267 |
| Ped | PedIntelligence.h after TaskSecondary.h | 3 → 1 | 356 → 120 |
| AnimBlendUpdate (empty `.pch`) | AnimBlendNode.h first | 1 → 0 | 130 → 0 |
| PC_PlantsMgr | AtomicModelInfo.h after the Collision headers | 2 → 0 | 55 → 0 |
| script3 | ColPoint.h added first | 1 → 0 | 80 → 40 |
| carai | General.h after Events.h | 5 → 4 | 99 → 99 (CTimer's three precompiled copies still sit out of order) |

Others move with them: Planes -64, CutsceneMgr_overlay -53, Physical -41 and non-text -322 (references into these
objects); Events +3, TaskThreatResponse +3, TimeCycle +11.

## How

- **Kit:** uil2's trypar.py (every single move of a unit's include lines, each compiled as a sibling), with three
  changes in scratchpad/wp4/kit: siblings of an EMPTY_PCH_UNITS or NO_PCH_UNITS unit get the unit's header (without that
  every variant compiled under the full `.pch`), `--add LINE` tries a new line at each place, and static own functions
  are counted (PC_PlantsMgr's `_IsLocTriVisible` has no external symbol, so the first run missed that AtomicModelInfo.h
  at the top moves it).
- Each kept line was measured game-wide: seq2, `link7.py --compare`, `build.py --link-only --link7` with imgattr, and
  bssdump.
- **Moves dropped:**
  - TaskCar's Vehicle.h after TaskCar.h: it puts UsesTandemSeating in place, but changes the unit's `.bss` order.
  - carctrl's ColModel.h after player.h: it puts GetBoundBoxMin/Max in place but takes player.h's GetLastTargetVehicle
    out. ColModel.h can't go ahead of player.h, which stays first for GetAIHeliToAttackPlayer (#1328).
  - carctrl's TaskTimer.h added after General.h: it only moves Timer's copy, which the Timer.h move does honestly.
  - taskallocator's PedGroup.h ahead of taskallocator.h: one copy fewer, but the image is 13 bytes worse.
- **No single move helps** in Collision, TaskGoTo, pickups, Heli, script7, phones, Stats, script10 or TaskAttack (only
  ColModel.h tried in TaskAttack). Each was swept over every move of every line, or over the row's header added at
  every place. Placeable.h added in IplStore or Collision doesn't help either. PC_GrassRenderer's and Entity's rows are
  same-header order: GrassRenderer's GenPointInTriangle sits ahead of CPPTriPlantBuffer's accessors in
  PC_GrassRenderer.h, which five units read; Entity's is in PtrList.h. Both are shared-header edits, outside WP4.

## Count room

- carctrl 430050: -4..+6 (it was -16..+3 on 976d19b1c, aud138). It fails at -6/-5 and +7/+8; every other shift from
  -32 to +31 matches. 42f3c0 still matches at all 64 shifts.
- carai 41da30: all 64 shifts match.

## Next

- carctrl's TaskTimer.h (2 copies), Debug.h's DebugLog and ColModel.h (2) have no single-line form. The same goes for
  IplStore's CSimpleTransform::GetTranslate, Collision's three, and the maths rows (WP6).
- PC_PlantsMgr's line has a window (ColModel.h to Collision.h), not one place: above ColModel.h the static moves. Its
  comment says so.
