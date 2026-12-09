# 2026-11-25: #3750 (tse) CTaskComplexSeekEntity's members in their header

**Asked:** ord8's census left three TaskSeekEntity.cpp functions out of place because of the class template
CTaskComplexSeekEntity<T>. libGTASA defines its members in TaskSeekEntity.h, where ours defined them in .cpp files.
The task was to move them into the header in libGTASA's order with our bodies, measure, pay the count cost if one
appears, and land the change if every gate passes.

**Baseline:** origin/main 8529b0773 (#4122 and #4123), `matches`. `link7.py --compare`: 178 of 11735 in 82 objects.

## What was there

The header only declared the members. Four .cpp files each defined their own copy of every member: script9.cpp,
script10.cpp, TaskGangs.cpp and TaskGoTo.cpp. PedGroup.cpp also defined the destructor. The texts were the same
apart from two things:

- script9.cpp and script10.cpp put CreateSubTask before ControlSubTask.
- script9.cpp and script10.cpp's ControlSubTask had `Invert(*pBoatStandingOn->m_pMat, ...)` where TaskGangs.cpp,
  TaskGoTo.cpp and Android have `GetMatrix()`.

libGTASA's DWARF (ord8's spec.py) puts the definitions after the class: the constructor at TaskSeekEntity.h:287, the
destructor at 316, Clone 324, MakeAbortable 362, CreateNextSubTask 379, CreateFirstSubTask 482, ControlSubTask 549,
CreateSubTask 742 and ComputeSeekPos 800. GetTaskType is defined in the class. That is TaskGangs.cpp's order. Android
puts the constructor in the class, but the DWARF has it outside.

## Done

- **The members moved into the header.** They use TaskGangs.cpp's text, in the DWARF's order, after the class's
  static constants, with GetTaskType in the class. All five .cpp copies are gone.
  - The bodies need four of Android's header includes: GlobalSpeechContexts.h, TaskGoTo.h, PlayerPed.h and
    pedplacement.h. The units that call the template without defining it (TaskSeekEntity.cpp, EventHandler.cpp,
    script8.cpp and others) now compile their own copies, as the original did.
  - The `GetMatrix()` form matches in every instance, including script9.cpp's and script10.cpp's. So the `m_pMat`
    form was never needed.
- **Count cost.** TaskSeekEntity.h is not in the precompiled header's closure. Three count-fragile units read it:
  EventHandler.cpp, PedGroup.cpp and train.cpp.
  - Windows mapped on main: EventHandler.cpp's 4c2610 fails at -16 to -8, PedGroup.cpp's 5f8180 matches at -1 to
    +4, and train.cpp's 6f8170 fails only at -23.
  - il-dump: PedGroup.cpp's and train.cpp's key symbols don't move, because the header comes after them in their
    include order. EventHandler.cpp's `"CompPotPedCollResp"` moves +48 (61831 to 61879), which is -16 and falls in
    its bad band. 4c2610 swapped two loads.
- **The payment (-2).** I removed the `CEntitySeekPosCalculatorVehicleId(int32)` declaration. Android and the DWARF
  (TaskSeekEntity.h:122, with no specification DIE) declare it, but no unit defines it and PC has no copy. That puts
  EventHandler.cpp at +46 (-18), inside its window. A comment at the site says so.
- **TaskSeekEntity.cpp in Android's order.** Its last three functions had been put at the end of the file to fit the
  old emission. They are VehicleId's ComputeEntitySeekPos, CTaskComplexFollowLeaderInFormation's (x, y) constructor
  and ~CTaskComplexFollowPedFootsteps. Moved back to Android's places, the unit goes from 3 of 32 to 0.
- **reorder.py** on the other units that instantiate the template now:
  - TaskAttack.cpp: 3 to 0. The header move alone had already taken it from 6 to 3.
  - TaskPolice.cpp: the header move took it from 2 to 4, because ArrestPed's and PolicePursuit's CreateSubTask now
    wait for the seek constructor's copy. reorder.py brought it back down to 2.
  - TaskGoTo.cpp, Population.cpp and TaskGangs.cpp: no better order found.
- Tried and not kept: the constructor in the class as Android has it. TaskPolice.cpp didn't change, and the DWARF has
  the constructor outside the class.

## Result

- `link7.py --compare`: **169 of 11735 in 80 objects** (was 178). COMDATs taken from the wrong run: 0 of 16173.
  Rebased onto #4124 (spl, 170 on main): **161 of 11735 in 77 of 473 objects**.
- ord4's bsscmp over the 16 units that read the header: the `.bss` name order is the same in every one.
- Scratch sweep over those 16 units: 19 to 10.
- Count windows on the final tree, before the rebase: EventHandler.cpp's 4c2610 matches at -32 to +1, PedGroup.cpp's
  5f8180 at -1 to +4 (the same as main), and train.cpp's 6f8170 everywhere but -14. EventHandler.cpp now has only +1
  to spare upward: a later change that adds 2 to 10 symbols ahead of `"CompPotPedCollResp"` breaks it.
- Same bytes. Every gate passes after the rebase.

Scratch: ~/.cache/gtasa-maintainer/tse/ (move.py, mv.py, order.py, one.sh, notes.md).
