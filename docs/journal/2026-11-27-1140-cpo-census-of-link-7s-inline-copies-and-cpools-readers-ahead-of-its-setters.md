# 2026-11-27: #3750/#3751 (cpo) census of LINK 7's inline copies by cause, and CPool's readers ahead of its setters

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools alone, LINK 7.0
linking cl's objects as they are. f21 found about 1,050 inline copies (COMDATs) laid out in another order than the
original's within their objects. Census them by cause, separate the ones that only follow another move, and land what
allowed source changes fix. (This is the maintainer's agent `cpo`, not zsrv's agent of the same name, whose census
7212743563 on #3750 this one builds on.)

**Answer:**
- On main cbc20fef2, **1,167 of LINK's 5,096 kept copies** are out of the original's order. The 18 own functions are
  link7's. Each copy is counted in the object LINK takes it from. That's the first object in link order that defines
  it, which is what `raw_object` reckons; it isn't always the object build.py's `.ready` copy gives it to.
- **310 of the 1,167 only follow the own functions' places.** Among the copies they're in order, but 46 own
  functions of 28 objects sit on the other side of a run of them. PedIntelligence alone has 102 behind 2 own
  functions, then script 38, streaming 38, AEUserRadioTrackManager 23, Main 16 and AESoundManager 16.
- Without those, 857 copies are out of order: 851 in 570 runs (a run moves as one block) and 6 that ride with an own
  function's run. So that's 570 independent moves, with 281 copies riding along. By cause:
  - include or parse order between own headers: 260;
  - holds that cross own functions: 108;
  - precompiled copies merged at another offset: 101 + 37;
  - templates: 71 + 28 + 24;
  - vtable groups and virtuals: 65 + 25 + 19 + 27 + 9;
  - implicit members: 38 + 4 + 1;
  - order inside one header: 12.
- **Landed: CPool's GetIsFree and GetReference ahead of SetIsFree and SetReference** in Pool.h.
  - This is the DWARF's order (Pool.h:80, 81 against 93, 97). cl 13 writes a class template's in-class members in
    declaration order, and all 24 pools whose four copies sit in one object have the readers first in the original.
  - Copies out of order: 1,167 → **1,128** (15 objects better, none worse). Own functions stay at 18.
  - `.text` in place: 90.38% → 90.41%. Objects at the original's address: 722 → 726.
  - `build.py --link-only --link7`: **472,828 → 471,529 bytes differ** in the compact exe, and 469,137 → 467,838 in
    the patched one.
  - Same bytes.

## Method (scratch `~/.cache/gtasa-maintainer/cpo/`)

- `seq2.py`:
  - For each cl object in link7's object order, it takes the `.text` sections in table order, which is the order LINK
    lays them out in.
  - Own functions are placed by the readied copy's `.f<address>`. A copy is placed by its name's address in the
    reference link, and only in the first object that defines it.
  - A longest increasing run on the original's addresses gives the copies to move, with own functions weighted 1000
    so that they anchor.
  - The older `seq.py` gave each copy to the object build.py's readied copy has it in. It counted 1,441 on fb78f6d33
    against seq2's 1,346, because a copy such as CTaskComplexLeaveAnyCar::Clone (4211c0) is ld's from TaskCar.obj but
    LINK's from carctrl.obj.
- `ownrel.py`: the same run with own functions weighted 1. The copies that saves are the ones that follow own
  functions' places.
- `blocks.py`: cuts each object into runs that are adjacent in both orders, and finds the runs that moved.
- `classify.py`: puts each moved run's first copy in a class by kind and by where it went.
  - The kinds:
    - tpl: a class or function template;
    - imp: an implicit member (`??_G`, or a constructor, destructor or `operator=` the class doesn't declare);
    - pch: its header is in precompiled.h's closure;
    - vt: a virtual;
    - vtg: a run holding a `??_G` or virtuals, which is a vtable group emitted at the first construction;
    - own: any other header.
  - Where it went: x-own (it lands between other own functions), same-hdr (it crosses only its own header's copies)
    or x-hdr (it crosses another header's copies).
  - The header is found by the demangled scope's class definition in src/.
- `pairs.py`: for each object, the header pairs whose copies come in one order in the original and in the other in
  ours.

## The census (main cbc20fef2, 851 copies in 570 runs, after the 310 that follow own functions)

| cause | copies (runs) | headers | objects |
|-|-|-|-|
| own header crossing another own header's copies (include or parse order) | 260 (≈180) | PedIntelligence.h 34, TaskAttack.h 16, VehicleModelInfo.h 15, Vehicle.h 12, ColModel.h 10, Entity.h 10 | Events 22, carctrl 18, EventHandler 18, script10 17, Ped 14 |
| own header copy crossing own functions (a hold in one build only) | 108 (85) | Entity.h 8, population.h 8, Pad.h 8, TaskJumpFall.h 4 | streaming 29, EventHandler 10, Pad 7, AudioEngine 5 |
| precompiled copy against own headers' copies (`.pch` merge offset) | 101 (76) | Streaming.h 15, Rect.h 14, Vector2D.h 10, Timer.h 9 | IplStore 17, entryexits 7, script10 7, Camera 7 |
| precompiled copy crossing own functions | 37 (23) | AnimBlendHierarchy.h 6, Renderer.h 5, Streaming.h 4 | streaming 11, AnimManager 8 |
| template members inside their class (T3/T4) | 71 (50), **34 (26) after this PR** | Pool.h 65 → 28 | (whole objects) Pools 22 → 17, CustomCarEnvMap 10 → 4, Route 6 → 0 |
| template copies crossing own functions or other headers | 28 + 24 (26 + 22 after) | `<std>` 12, Pool.h 22 → 18, Store.h 9 | AEUserRadioTrackManager 8, ModelInfo 9, IplStore 7 |
| vtable groups (constructor, virtuals, `??_G`, emitted at the first construction) | 65 + 25 + 19 | PedIntelligence.h 21, TaskBasic.h 12, TaskCar.h 15, TaskGoTo.h 12, TaskAttack.h 8 | script8 27, EventHandler 34, ModelInfo 10, TaskAttack 8 |
| single virtuals in vtable-slot order | 27 + 9 | Bike.h 6, Vehicle.h 5, Events.h 7, TaskPartner.h 4 | Bike 6, Events 4, Vehicle 4 |
| implicit members after their first user | 38 + 4 + 1 | TaskAttack.h 4, handlingMgr.h 3 | TaskAttack 4, Collision 3, Ped 3 |
| definition order inside one non-template header | 12 (9) | pathfind.h 3, TaskAttack.h 2 | pathfind 3 |
| own-header copy crossing only precompiled copies | 19 | Placeable.h 3 | — |

**Own-function places (310 copies).** These copies are in order with each other, but own functions sit among them in
another place. PedIntelligence.obj is the big one, with 102 copies behind 2 functions:
- The original has PedIntelligenceReturnFalse (5feba0) between CSexyPedScanner's and CNearbyFireScanner's
  PedIntelligence.h copies, and nullsub_402 (5fec80) between CDecisionSimple's and CDecisionMakerTypes'.
- Ours has both after all of the header's copies.
- An own function in the middle of a header's copies is what a precompiled header gives: a `.pch` inline reaches the
  back end only once the unit's own IL has caught up with it (docs/symptoms/2026-11-23-0222-*). So this is a lead on
  the original's precompiled header, not on PedIntelligence.cpp.
- script (38), streaming (38), Main (16) and AESoundManager (16) look the same way.
- *Note (pchc, 2026-11-27):* the precompiled-header reading doesn't hold. The two PedIntelligence functions, and the
  ones in script, streaming, Main and Frontend, are 16-byte stubs with no caller at header inlines' places. 209 of
  the 310 are those stubs' copies, not a `.pch` merge
  ([symptom](../symptoms/2026-11-27-1141-an-own-stub-among-the-originals-inline-copies-is-a-header-inline-copy-not-a-precompiled-merge.md)).
  AESoundManager's is `CAESound(CAESound &)`, which has code.

**Include order is diffuse now.** pairs.py finds 674 header pairs disagreeing in 790 object verdicts. The most
consistent is TaskAttack.h ahead of PedIntelligence.h, in 6 objects with none against (script10, Events, EventHandler,
Camera, Game, PedFight). Next come Vehicle.h ahead of VehicleModelInfo.h and matrix.h ahead of Timer.h (5 each). No
pair is wrong in every unit any more, after #4190 and #4239. TaskAttack.h/PedIntelligence.h touches EventHandler's
narrow window and cp4's Events.h, so it's a lead.

**EH tables and data.** A COMDAT's `.text$x` funclets and `.xdata$x` tables are associative to it, so LINK lays them
out in its order: they follow the census above. Data COMDATs (vtables, strings, `__real@`) are rdl's `.rdata`
census (#3736 7214809565).

## The fix: Pool.h

| trial | change | copies out of order | own | verdict |
|-|-|-|-|-|
| A | the four accessors at the DWARF's places (GetIsFree and GetReference after GetSlot, SetIsFree and SetReference last) | 1,441 → 1,413 (seq.py) | 18 → **22** | rejected: CObject's, CPed's, CPedIntelligence's and CVehicle's `operator new(size_t, int)` wait, since New(int) → SetNotFreeAt → SetIsFree is then defined later (the hold Pool.h's comment names) |
| B | the DWARF's whole layout, with bodies after the class (197-424) | — | — | rejected: the build stops matching (Camera's ProcessArrestCamOne, Process_DW_BirdyCam and Process_DW_HeliChaseCam, ConstructStatLine, PedGroup's 5f8180): out-of-class template definitions add symbols |
| **D** | **GetIsFree and GetReference ahead of SetIsFree and SetReference, all four still first** | 1,167 → **1,128** (seq2) | 18 | **landed**: a pure swap, so no symbol is added or moved past another file's key, and no inline calls a later one |
| E | D, plus GetSlot's declaration on the line before GetIsFree's (DWARF :79) | 1,128 → 1,128 | 18 | no effect at all, the same image: a member whose body is after the class comes out by its definition, not its declaration. That's a limit on T3 (2026-11-27-0958-*templates*): cp3's t23 had every body outside the class |

In the original, D's order holds in every pool with all four copies in one object: 24 of 24 (CPool<CBuilding>'s
403f20 GetIsFree, 403f30 GetReference, 403f50 SetIsFree, 403f80 SetReference). Android's Pool.h has the same order
(:167-168, then :179/:186).

What's left in Pool.h's templates (28 inside the class, 18 elsewhere) needs the round model:
- Pools.obj's 17-copy run of Flushes: the original writes them a round after every pool's flag accessors.
- GetSlot: the original has it right ahead of GetIsFree (ColStore 410570, stuntjump 49c3b0, Task 61a470).
- CStore's ForAllItemsUsed in ModelInfo.obj (9): one round later.

**Measured** (measure.sh: build.py, seq2.py, `link7.py --compare`, `build.py --link-only --link7`, then the ld relink):

| | main cbc20fef2 | this PR |
|-|-|-|
| build.py | matches | matches (23343eaae1b8ec10) |
| copies out of order (seq2) | 1,167 in 158 objects | 1,128 in 154 |
| own functions out of place | 18 in 12 | 18 in 12 |
| `.text` in place | 0x3c45f6 (90.38%) | 0x3c4ac5 (90.41%) |
| `.rdata` in place | 89.97% | 89.97% |
| objects at the original's address | 722 of 883 | 726 of 883 |
| COMDATs from an object whose run isn't the original's | 0 of 16173 | 0 of 16173 |
| `build.py --link-only --link7`, compact | 472,828 bytes differ | 471,529 |
| the same, patched | 469,137 | 467,838 |

Gates: see the pull request.
