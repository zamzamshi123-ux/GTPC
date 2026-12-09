# A caller held by a waiting in-class inline comes out in place when the inline's body is written out at the call

Family: order

**Symptom:** after a header inline is moved to where libGTASA's DWARF defines it, a unit gets a function more out of
place and no definition order brings it back. #4110 (ordw) put ModelInfo.h's `CModelInfo::GetColModel(int)` in the
class (ModelInfo.h:79) and `GetModelInfo(int)`, which it calls, after the class (85), as libGTASA's DWARF has them.
So GetColModel(int) waits, and so does every caller of it
([11-24-1058](2026-11-24-1058-an-inline-that-calls-an-inline-whose-body-comes-later-is-compiled-at-the-end-of-the-unit-and-no-il-releases-its-callers.md)).
TaskPolice.cpp went from 2 to 3 out of place: `CTaskComplexPolicePursuit::CreateSubTask` (68d910) was held, and the
original emits it in its first pass. aud56 found the floor: with CreateSubTask, its callers CreateFirstSubTask and
ControlSubTask, ArrestPed's CreateNextSubTask and KillCriminal's ControlSubTask all waiting, the longest in-order run
leaves 3 out whatever the definition order. `reorder.py --rounds 2` found nothing better, and Android's order gave 6.

**Try:** write the inline's body out at the call (ordr, #4113, #3750). CreateSubTask's seek-entity radius read
`CModelInfo::GetModelInfo(pPed->m_pMyVehicle->GetModelIndex())->GetColModel().GetBoundRadius()` (TaskPolice.cpp:835),
which is GetColModel(int)'s body. The caller no longer calls the waiting inline, only the one after the class, which
is ready. TaskPolice.cpp went from 3 to 2, `link7.py --compare` (with TaskGangs.cpp and batextur.c reordered in the same
PR) from 206 to 202, with the same bytes and every count-fragile function still at 0.

- It's readable, so it needs no tag: an inline's expansion written out in a function body is one of the plain forms
  CONTRIBUTING.md names. libGTASA's DWARF shows the original called GetColModel(int) there (an inlined
  GetColModel(int) at libGTASA's TaskPolice.cpp:1311), so #4113's body flagged the form for the maintainer, who
  merged it.
- It only helps where the original didn't hold the caller. The same expansion in carctrl.cpp (3), script4.cpp (1),
  Automobile.cpp (3) and TaskCollisionResponse.cpp (4) changed nothing, and TaskGangs.cpp went from 1 to 3, so the
  DWARF's layout of ModelInfo.h is right for those units and their callers waited in the original too.
- A header move toward the DWARF that costs one unit a function, while freeing many elsewhere, is still the right
  header. TaskPolice's 3 was the cost of a correct ModelInfo.h, not a sign it was wrong (aud56). PC's original probably
  had more waiters in that unit than ours, at least ArrestPed's CreateFirstSubTask.

**Since undone (tpr, #3750):** #4140 (ord10) put TaskPolice.cpp in the original's definition order under a joined IL
order model, and after that the written-out body doesn't change the unit's emission. On 84bce19f9, CreateSubTask
calling `CModelInfo::GetColModel(pPed->m_pMyVehicle->GetModelIndex())`, as Android's text and libGTASA's DWARF have
it, gives the same bytes and a `link7.py --compare` output identical line for line (130 of 11735 out of place either
way, 68d910 at +0x20 in both), so the call is back in the original's form. The technique still stands; recheck a
written-out inline whenever its unit is reordered.

Before trying it, check by the object (ordr's `late.py` lists one object's emission with each function's callees)
that the caller waits only on that inline, and keep the change only if the unit's count falls with `try-func.py`
"0 failed". ordr's kit is in `~/.cache/gtasa-pc/fm/ordr/kit/` (`heldcalls.py`, `late.py`, `expand.py`, the
GetColModel(int) rewriter).
