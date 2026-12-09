# A precompiled copy written at its first user's place backs the include that brings that user, and cwprobe maps identical at all 64 shifts show no hidden payment

Family: calls

**Symptom:** you're placing a unit's include lines by its copy run in the original
([11-27-0958](2026-11-27-0958-libgtasa-records-no-include-order-so-the-originals-copy-order-is-the-evidence-a-header-pair-wrong-in-every-unit-is-an-include-inside-a-header-and-in-one-unit-a-cpp-include.md)),
and one header has no copy of its own in the object, or only a copy that could come through another header. The run
seems to leave its place open. PedIntelligence.obj on main 0427f2780 had 7 copies out of order (seq3). The original's
run, from config/matched, is:

| address | copy | header |
|-|-|-|
| 5fe8c0-5fe920 | CTaskTimer::IsSet, CTickCounter's five | TaskTimer.h |
| 5fe930, 5fe960 | CEffectUserList::IsUserModel, IsUserType | 2DEffect.h |
| 5fe9a0 | `CVector2D operator-(const CVector2D &)` | precompiled |
| 5fe9c0 | CPedType::IsGangType | PedType.h |
| 5fe9e0, 5fe9f0 | CEventHandler::IsRespondingToEvent, ResetHistory | EventHandler.h |
| 5fea00 | CTask::GetParent | Task.h |
| 5fea10 | CTaskSimpleDuck::GetControlType | TaskSecondary.h |
| 5fea20 | CTaskSimpleGoTo::GetMoveState | TaskGoTo.h |
| 5fea30 on | PedIntelligence.h's bodies | |

Ped.h has no copy of its own there. IsGangType's PedType.h could come in alone.

**Try:** read a precompiled inline's copy as a marker. Here operator-'s copy came out where the bodies of the header
that first uses it were compiled, and it moved with that header in every trial. So its place in the run is that
header's place. (How a precompiled inline reaches the back end:
[11-23-0222](2026-11-23-0222-a-precompiled-inline-reaches-the-back-end-once-the-unit-has-compiled-as-much-as-comes-before-it-in-the-header.md).)
inc4's #4315 (e2f407973) used operator- that way:

- **On main**, TaskBasic.h came first, and its line 13 brought Ped.h in. operator- came out right after TaskTimer.h's
  copies, next to IsGangType (5fe940/5fe960). main's map shows operator- following Ped.h.
- **inc4's trial t1** had the new top block without Ped.h in it. operator- came out after GetParent.
- **Trial t2** put Ped.h right after 2DEffect.h. operator- and IsGangType landed on 5fe9a0/5fe9c0.
- **PedType.h alone** in that place doesn't move operator- (aud125), so the place is Ped.h's.

What landed (src/Game/Peds/PedIntelligence.cpp:7-12, under a comment that gives the run):

```cpp
#include "../Task/TaskTimer.h"
#include "../Renderer/2DEffect.h"
#include "Ped.h"
#include "../EventHandler/EventHandler.h"
#include "../Task/TaskBasic.h"
#include "../Task/TaskSecondary.h"
```

Pools.h moved after PedGroup.h too: GetGroupDecisionMakerType 5ff920, then GetPedIntelligencePool 5ff930.
PedIntelligence.obj went 7 → 2, and its copies from 5fe8c0 to 5fea10 are all at the original's addresses. #4315 did
the same in three more units, each backed by its run:

- PedAttractor.cpp: Pools.h after TaskBasic.h, so GetQueueSlot comes at 5e9590 and then GetPedAttractorPool at 5e95a0.
  1 → 0.
- Main.cpp: credits.h after script.h. That gives CHeli::GetNumberOfHeliSearchLights 53d590,
  CTheScripts::GetNumberOfSearchLights 53d5a0, then CCredits::Render 53d5b0. 1 → 0.
- script.cpp: PedGroup.h after Events.h, so SetMission (463490, a script10.cpp row whose copy is in script.obj's run)
  comes before SetMaxSeparation (4634b0). 11 → 10.

seq3 went 326 → 318. Strict byte-exact went 16,126 → 16,171 and at-address 18,416 → 18,449, with 0 lost and 0 newly
differing. Objects at the original's address went 783 → 785, and pairreg fixed 7 and regressed 0 (inc4; aud125, #3750
[7237122122](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7237122122)).

**The weak point** is TaskBasic.h. It has no copy of its own in PedIntelligence.obj, and its line is pinned only by
GetParent, which is Task.h's. TaskSecondary.h brings Task.h too, so "after EventHandler.h" is all the run fixes, and
the exact slot is a free, readable choice (aud125).

**The lead left** is TaskGoTo.h. GetMoveState (5fea20) backs it ahead of PedIntelligence.h's bodies. inc4's t1 moved
it as well, with the copies the same (7 → 2). But CPedStuckChecker's constructor (the original's 5ff980) is still in
PedIntelligence.h, and every copy from it to Events.h's last then came out 16 bytes late. `.text` in place fell from
0x3fa9cd to 0x3fa26f. libGTASA and Android define the constructor in PedIntelligence.cpp. Moving it there is a count
question, as PedGroup's room is -1..+4.

**Android's lists disagree, and that doesn't count against these.** Android's lists agree for Main.cpp (script.h :44
before credits.h :66), script.cpp (Events.h :43 before PedGroup.h :64) and PedIntelligence.cpp's Pools.h after
PedGroup.h. They differ for PedIntelligence.cpp's top block (PedIntelligence.h first, then Ped.h :2, 2DEffect.h :22,
TaskBasic.h :44 and TaskSecondary.h :49, with no TaskTimer.h or EventHandler.h) and for PedAttractor.cpp (Pools.h :9
before TaskBasic.h :16). Those lists come from Android's own early decompilation, and its compiler writes
linkonce_odr inlines at first use, so its bytes can't tell the orders apart. PC's copies accept only one, so by the
2026-11-27 ruling PC's order stands. aud125 suggests an (RV)-style note and an Android-side issue, which are optional.

**No hidden payment: compare the cwprobe maps, not just the rooms.** An include move in a .cpp could pay a count
quietly. aud125 ruled it out three ways:

- **None of the four units has a count-fragile function.** The precompiled header is forced in with `/FI`, so a .cpp's
  include line can't reach another unit.
- **crX's `cwprobe.py --full`** (zsrv's scratch `research/crX/bin/`) writes a map for each of the 26 count-fragile
  functions: at each of the 64 shifts, whether the function still matches. aud125's `cwcmp.py`
  (`fm/aud125/kit/`) compares two such `--json` files mark by mark at every shift. All 26 maps were identical at all
  64 shifts, for 0427f2780 → e2f407973 and again for e2f407973 → cd9f04a8d. Equal rooms only say each window's edges
  are the same. Identical maps say no residue anywhere moved.
- **The raw objects** (objcmp, with cl's `$L`/`$T` numbers normalised by txtnorm.py): only the 4 objects differ, and
  only in `.text` COMDAT order. Every COMDAT's bytes are the same, and `.bss`, `.CRT$XCU`, `.data` and `.rdata` are
  the same in all 476 objects. newsyms is 0 new and 0 lost.
