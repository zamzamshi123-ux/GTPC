# Events.h's place in EventHandler.cpp and its own tail follow the original's copy runs, and three include PRs took seq3 from 424 to 342

Family: calls

**Symptom:** EventHandler.obj has 63 copies out of the original's order (seq3 on main 7e5aa8499, doc67's round 14),
and the last 4 bytes of the `.rdata` knot are still off. CEventLeaderExitedCarAsDriver's vtable sits after the task
constructors' vtable group, where the original has it at 85b898
([doc67's knot file](2026-11-28-0151-eventhandlers-and-aeweathers-rdata-knot-came-undone-in-two-steps-and-the-right-first-step-dropped-main-to-75-percent.md)).
Events.obj (10) and carai.obj (10) have the same kind of leftovers. Definition order can't move a vtable group, only
include order
([11-27-1648](2026-11-27-1648-a-vtable-group-with-an-inline-constructor-is-anchored-where-its-class-is-declared-so-no-cpp-construction-order-moves-it-only-include-order.md)).
And cl 13 writes a copy where its body is parsed, so the original's copy runs give the include order
([11-27-0958](2026-11-27-0958-libgtasa-records-no-include-order-so-the-originals-copy-order-is-the-evidence-a-header-pair-wrong-in-every-unit-is-an-include-inside-a-header-and-in-one-unit-a-cpp-include.md)).

**Try:** read each reader's run of copies in the original (link7's `--emulate-order` map, which has the original's
addresses) and move the include lines to it, one step at a time, on the latest main. Here it took three include-only
PRs, each with the same bytes (23343eaae1b8ec10) and each audited strictly by a separate agent:

| step | PR | change | seq3 | also |
|-|-|-|-|-|
| before | #4261 (vt1), #4265 (the maintainer's inc) | EventHandler.cpp's list in copy order with Events.h kept last, for #4242's `.rdata`; Events.h's TaskAttack.h and PedIntelligence.h moved from its top to its tail | 424 | `.rdata` 99.62% after #4294 |
| 1 | #4301 (evh, aud121) | EventHandler.cpp includes Events.h right after TaskGoTo.h | 424 → 368 (EventHandler 63 → 7) | EventHandler.obj's `.rdata` at the original's layout (85b898 the LeaderExited vtable, 85b8dc OnEscalator's, 85b900 `__real@3f400001`); `.rdata` objects 335 → 336; EventHandler functions at their address 103 → 156 of 263 |
| 2 | #4303 (evh2, aud122) | Events.h has Vehicle.h ahead of Ped.h, and Wanted.h between Ped.h and PlayerPed.h | 357 → 353 (carai 10 → 6) | carai functions at address 42 → 49 |
| 3 | #4306 (evh3, aud123) | Events.h's tail drops TaskAttack.h and PedIntelligence.h, and Events.cpp includes them right after Events.h; EventHandler.cpp's Events.h goes right after Ped.h; seven readers get the lines they lost | 353 → 342 (Events 10 → 4, EventHandler 7 → 3, script8 1 → 0) | `.text` in place +0x3a1, objects at address 777 → 778, pairreg 3 fixed and 0 regressed |

Between steps 1 and 2, 368 → 357 is the maintainer's #4302 (inc3). The maintainer's figures are cpo2's seq2, so
they're on another scale. With #4304 too, main 05fc11ddc is at seq3 **339** (doc68, fresh), which is aud123's
combined prediction (main + #4304: 339, own 17, 779 objects).

What main has now (src/Game/Event/Events.h:18-23, Events.cpp:2-12, EventHandler/EventHandler.cpp:5-23):

```cpp
// Events.h
#include "../Vehicles/Vehicle.h"   // carai.obj: CVehicle's 41bdc0-41be10,
#include "../Peds/Ped.h"           //   CPed's 41be20-41be40,
#include "../Core/Wanted.h"        //   PoliceBackOff 41be50, GetWantedLevel 41be60
#include "../Peds/PlayerPed.h"
// ... the classes, then only PedGroup.h at the tail (Events.h:2045)

// Events.cpp: Events.h's copies 4abc30-4abd10, then each of these headers' in this order (4abd20-4abf00)
#include "Events.h"
#include "../EventHandler/EventHandler.h"
#include "EventGroup.h"
#include "../Task/TaskAnims.h"
#include "../Task/TaskGoTo.h"
#include "../Task/TaskAttack.h"
#include "../Peds/PedIntelligence.h"

// EventHandler.cpp: Events.h's copies 4b7ee0-4b84d0 follow Placeable.h's 4b7ec0-4b7ed0
#include "../Peds/Ped.h"
#include "../Event/Events.h"
#include "../Task/TaskSecondary.h"  // 4b8500
#include "../Task/TaskGoTo.h"       // 4b8510-4b8530
#include "../Task/TaskAttack.h"     // 4b8540-4b8570
#include "../Peds/PedIntelligence.h" // 4b8580-4b8660
```

**What was tried and dropped** (evh, on 7e5aa8499):

- Events.h after Timer.h, which is Android's place, or after EventHandler.h: ComputePlayerCollisionWithPedResponse,
  ComputeDeadPedResponse and ComputeSpecialResponse wait to the unit's end. Own functions go 18 → 21 and `.rdata` to
  98.16%. It's likely the precompiled offset hold, but not proved.
- Events.h after Ped.h with the old tail: one pair reversed, as the tail's TaskAttack.h came ahead of TaskGoTo.h.
  Once step 3 took TaskAttack.h out of the tail, right after Ped.h was free, and step 3 moved Events.h there.
- Android's EventHandler.cpp include list is no evidence: it has been the same since its first commit, a decompiler's
  list (aud121).

**How strong the evidence is** (aud123, #3750
[7234376011](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7234376011)):

- **Strong against the old tail.** Three objects have headers the reader itself includes sitting between Events.h's
  copies and TaskAttack.h's or PedIntelligence.h's:
  - Events.obj: EventHandler.h, EventGroup.h, TaskAnims.h and TaskGoTo.h, 4abd20-4abd70;
  - EventHandler.obj: TaskSecondary.h 4b8500 and TaskGoTo.h 4b8510, ahead of TaskAttack.h 4b8540;
  - script8.obj: Events.h's GetResponseTaskType 48e1b0, then PedGroup.h's SetGroupCreatedBy 48e350, TaskSecondary.h's
    CTaskSimpleSay() 48e360 and TaskGoTo.h's CTaskComplexWanderStandard() 48e4f0, then PedIntelligence.h's
    AddTaskSecondarySay 48e730.
- **Only moderate for "the original's Events.h included neither".** Only script5 and Automobile get the two headers
  through Events.h alone, and the original keeps no copy of either header in them, so they say nothing. A tail that
  brought the in-between headers in first can't be excluded, but it would be contrived, and Events.obj and
  script8.obj together rule out any one fixed tail order holding PedGroup.h, TaskGoTo.h and PedIntelligence.h.
- **PedGroup.h fails the same test.** Events.obj has CPedGroupIntelligence::GetCurrentEvent at 4abf70, after the task
  headers' copies, so by Events.obj's standard PedGroup.h isn't in the tail either. #4306 kept it for other readers
  (moving it is +2 in inc2's include model), so the comment's "So the original's Events.h brought in neither"
  (Events.cpp:5) says more than Events.obj alone shows. That's wording.
- **Some lines only compensate.** The readers' lines in carai, carctrl, script11 and script12 put back the place the
  old tail gave these headers. Every address cited checks out, but they agree with the runs rather than prove anything
  (see [the next file](2026-11-28-0514-a-reader-that-includes-a-header-itself-ahead-of-the-one-under-test-agrees-with-any-order-so-only-a-reader-that-gets-it-through-that-header-is-evidence.md)).
  PedGroup.cpp's TaskAttack.h and PedIntelligence.h lines are a count hold, not backed by copies: without them
  5f8180 AllocateDefaultTasks changes 9 bytes. script5.cpp's and Automobile.cpp's lines are there only so they compile.

**The rooms it moved** (cwprobe `--full`, evh3, confirmed by aud123): TaskPolice -31..+5 → **-0..+32**, so it has no
downward room. aud123 found its one bad residue for 68dc60 went from +6 to 63 (that is, -1), so only a net -1 mod 64
ahead of it breaks it. train -1..+32 → -22..+32, carctrl -16..+11 → -31..+11, gangwars -28..+32 → -12..+32. The rest
are as before. #4304 compiles no count-fragile unit differently (pcho), so main has these rooms.

**What's left** (doc68's maps on main 05fc11ddc):

- **Events.obj, 4.** Among them are three copies the original writes after the task headers' copies:
  - CWeather::IsRaining, ours 4abb90 and the original's 4abf50 (weather.h, precompiled);
  - CPools::GetEventPool, 4abd40 and 4abf80;
  - CPedGroupIntelligence::GetCurrentEvent, 4abd50 and 4abf70 (PedGroup.h).

  evh4 claimed PedGroup.h out of the tail (#3750 7234443597), and has to measure TaskPolice's -1 first.
- **EventHandler.obj, 3:**
  - CAnimBlendStaticAssociation::IsFlagSet and CAnimBlendAssociation::GetBlendDelta come through Ped.h, ahead of
    Events.h, at 4b7ec0/4b7ed0. The original has them at 4b84e0/4b84f0, after Events.h's block.
  - CPedIntelligence::ClearTaskEventResponse is at 4b8580 and the original's at 4b8610. It's a declaration-order
    question inside PedIntelligence.h (vt1's lead).
- **A comment nit**, carried since #4301 (aud121, aud123): the original's 4b7ec0 is CSimpleTransform::GetTranslate,
  so the comment at EventHandler.cpp:6-7 should say Placeable.h's copies, not CPlaceable's. evh4's claim includes it.

**Since then** (round 16):

- The comment nit and the "neither" wording were fixed in #4311 (evh4).
- PedGroup.h left Events.h's tail in #4314 (evh5), together with the PedAttractor.h → Pools.h chain break that
  GetEventPool needed
  ([the chain file](2026-11-28-0933-a-header-that-includes-another-only-for-an-in-class-body-puts-that-headers-copies-ahead-in-every-reader-so-moving-the-body-to-its-cpp-breaks-the-chain-and-places-the-copies.md)).
  GetCurrentEvent and GetEventPool are at 4abf70 and 4abf80.
- #4316 (hld3) placed CEventPotentialWalkIntoFire::AffectsPed.

On cd9f04a8d Events.obj has 1 copy out of order and EventHandler.obj 3 (doc69). Events.obj's is CWeather::IsRaining,
which is precompiled.
