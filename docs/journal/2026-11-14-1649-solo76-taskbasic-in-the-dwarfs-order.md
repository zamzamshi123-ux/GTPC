# 2026-11-14: TaskBasic.h in the DWARF's order; PedGroup.cpp's pad stays (solo76)

From main at 2ad37c38a, for #1602 (PedGroup.cpp's pad for `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks`,
5f8180, whose `??0CTaskComplexSequence@@QAE@XZ` must be 7 mod 64).

**Done:**
- Read TaskBasic.h's layout from Android's original DWARF (`lib/armeabi-v7a/libGTASA.so`): 68 classes, 37 of them ahead
  of `CTaskComplexSequence` (line 2069). Ours had all 68, but only 11 ahead of it: `CTaskSimpleFinishBrain` (the
  DWARF's last, line 3452) and `CTaskSimpleTired` were near the top, and the Die/Dead/Sit/TrafficLights/HitResponse/
  Sunbathe/UseEffect/WaitAtAttractor/UseAttractor/WaitForBus/WaitForPizza classes came after it. TaskBasic.h's classes
  are now in the DWARF's order (moved whole, no body changed), with `class CScriptedEffectPair;` moved up to the forward
  declarations.
- Added the four declarations the DWARF shows ahead of the constructor that we lacked and PC can have, as Android
  declares them: `CTaskSimpleDrownInCar::FinishAnimDieCB`, `CTaskComplexDie::CreateSubTask`,
  `CTaskSimpleDead::GetMaxBloodPoolRadius`, `CTaskComplexObserveTrafficLights::CreateSubTask`.
- `CTaskComplexSequence`'s data members moved after its methods, where the DWARF has them (2215-2224, the constructor
  at 2087).

**Measured** (`il-dump.py`, the constructor's number with no pad, mod 64): main 6; classes in the DWARF's order 41;
data members after the methods 35; the four declarations 44. Needed: 7. The pad goes from 1 declaration to 27, and
`try-func.py --all`, the build and the non-matching link all pass with it; no other function flipped (Camera.cpp's pads
included).

**Learned:** what else the original has ahead of the constructor is mobile: `Serialize` and a static `CreateTask` in
almost every class, and their locals (symptom 2026-11-14-1649). With those out, nothing left in TaskBasic.h is the
original's and missing, so the rest of the count is in our headers ahead of TaskBasic.h in PedGroup.cpp, which no
DWARF lists. The pad stays a FAKEMATCH; #1602 stays open.

**Next:** the pad can only go when the headers PedGroup.cpp includes ahead of TaskBasic.h are the original's too. Not
done here: `CTaskComplexSequence`'s methods in the DWARF's order (only after the constructor, so they don't move it).
