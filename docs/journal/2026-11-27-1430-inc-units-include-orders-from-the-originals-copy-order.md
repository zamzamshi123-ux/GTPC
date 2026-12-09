# 2026-11-27: #3750/#3751 (inc) 43 units' include orders from the original's copy order

**Asked (maintainer, 2026-11-27):** take the largest cause in cpo's census of LINK 7's out-of-order inline copies:
"include or parse order between own headers", 260 copies, led by PedIntelligence.h 34, TaskAttack.h 16,
VehicleModelInfo.h 15, Vehicle.h 12, ColModel.h 10 and Entity.h 10. For each unit and header, find an include order
that gives the original's copy order. The backing can be Android's includes, libGTASA's CU file order or the original's
copies. Own functions must not move, and no count window may break.

**Answer:**
- **Include lines only, in 43 units' .cpp files and in Ped.h.** No inline moved, no definition moved, no declaration
  was added and none removed.
- On main f5373deff, copies out of order go **1,041 → 876** (cpo's seq2). Own functions stay at 18.
- `.text` in place: 90.99% → **91.98%**.
- `build.py --link-only --link7`: **446,483 → 400,348 bytes differ** in the compact exe, and 442,792 → 397,053 in the
  patched one.
- Of the objects whose count changed, 43 are better and none are worse.
- Every object's `.bss` name order is unchanged, and so are the bytes.
- The census class itself ("own" copies crossing another header's copies) goes 278 → 163.

## Method (scratch `~/.cache/gtasa-maintainer/inc/kit/`)

- **A model of the copy order, with no compile** (`model.py`).
  - The kit expands a unit's includes as the preprocessor does: in place, with the include guards, and with the
    precompiled header's closure already seen.
  - Each header's plain inline copies sit where its first content segment is parsed, which is right after its leading
    include block.
  - On main, this order explains our own head-region copy order with 23 inversions in 1,953 adjacent pairs. The misses
    are units whose own header includes others mid-file, and bodies defined in another header.
  - A plain copy is one that isn't a template, precompiled, held or implicit. This follows cl 13's rule from cp4's,
    cpo's and aud102's test units: a copy comes out where its body is parsed
    ([11-27-0958](../symptoms/2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md)).
- **The search** (`opt.py units`). For each unit, it makes greedy single moves of its include lines. The score is
  the head-region copies out of the original's order, by a longest increasing run on the reference link's addresses.
  Instant.
- **The check** (`cinc.py --cand`, `guided.py`). Each candidate is compiled as a temp copy beside the unit and
  accepted only if all of these hold:
  - its real copy count (seq2's own-anchored run over that object) drops;
  - no own function moves;
  - the `.bss` name order is the same;
  - every own function's bytes are the same.

  `guided.py` compiles the model's 16 best moves each round, for the units whose full greedy result failed that check.
- 34 units took the model's whole result. Nine more took a partial one: script9 its first step, and guided.py's for
  IplStore, Vehicle, TaskGoTo, TaskCar, Automobile, pickups, TaskAttack and Events.
- Whole-game header moves (`opt.py headers`) are scored the same way, summed over every unit that reads the header.
  After the unit moves, the only one worth more than 2 copies was Ped.h's.

## What changed

- **Ped.h** included PedIK.h twice, at :14 ahead of Weapon.h and at :16 after it. The first one is dropped, so PedIK's
  copies come after Weapon's. That's the original's order in each unit that keeps both, and Android's Ped.h has PedIK.h
  once.
  - Copies: 964 → 961.
  - EventHandler.cpp's 4c2610 window is -7..+16 both with and without this change. PedGroup.cpp's 5f8180 stays at
    -3..+2.
- **The units** (copies out of order, main → this PR):

  | unit | change |
  |-|-|
  | script8 | 27 → 1 |
  | script10 | 29 → 10 |
  | ModelInfo | 12 → 1 |
  | Collision | 19 → 11 |
  | Camera | 22 → 14 |
  | Ped | 20 → 12 |
  | garages | 12 → 5 |
  | script9 | 10 → 5 |
  | TaskCarAccessories | 7 → 2 |
  | TaskGoTo | 10 → 6 |
  | replay, script11 and Object | -4 each |
  | IplStore, TaskBasic, TaskCar, Automobile, Vehicle, CutsceneMgr_overlay, script13 and ClumpModelInfo | -3 each |
  | 23 more units | -1 or -2 each |

  - script8's 27 was most of cpo's "vtable group" run there. Once Events.h is included right after Route.h, its
    classes are parsed ahead of the other Task headers', and their copies come out as the original's do (#3750
    7217928995 told vt1).
  - Collision.cpp no longer starts with Ped.h. Its first copies in the original are Placeable's, ColBox's, ColModel's,
    ColPoint's and Collision.h's (411990-411cf0), and only then CEntity's, CPed's and CPedIntelligence's (411d10-411e00).

## What's left of the class (163 copies), by header

- **PedIntelligence.h 30 and TaskAttack.h 12.** These sit mostly in Events (22), EventHandler (18), carctrl, PlayerPed
  and Ped.
  - Events.obj's original run has every Events.h body (4abc30-4abd10) ahead of EventHandler.h's, EventGroup.h's,
    TaskGoTo.h's, TaskAttack.h's and PedIntelligence.h's (4abd20-4abf00). So the original's Events.h didn't include
    PedIntelligence.h or TaskAttack.h at its top.
  - The model gives moving both to Events.h's tail (beside PedGroup.h) -7 copies alone, or -19 with the readers' .cpp
    includes re-searched, EventHandler -10 and Events -5 among them.
  - Not done here. It reaches EventHandler.cpp's narrow window, and doc63 found that the same move shifted TaskPolice's
    68dc60 by 4 bytes. It's a lead for one PR with its own count measure.
- **VehicleModelInfo.h 14** (carctrl, garages, script10, Automobile) and **Vehicle.h 6.** In those units the original
  has CVehicle's copies ahead of CVehicleModelInfo's, and only Vehicle.h includes VehicleModelInfo.h (:11, at its top).
  #4239 moved it to Vehicle.h's tail and no object changed, and the model doesn't rank that move either. What's left
  is in carctrl and Automobile, below.
- **carctrl (18) and carai (8).** No include move passes the check. Every candidate changes `.bss` order (handlingMgr.h's
  and Camera.h's constants) or carctrl's count-fragile 42f3c0. So these orders are already bound by the original's
  `.bss`.
- **TaskCollisionResponse, TaskEmergencyServices and phones.** Every candidate makes a hold (own functions out of
  place: 11, 11, 1), because an inline then calls one defined later.
- **ColModel.h 6, TaskGoTo.h 7, and the rest at 4 or fewer.** These are the single moves the greedy can't reach. The
  header they need first is brought in by another one.

Gates: see the pull request.
