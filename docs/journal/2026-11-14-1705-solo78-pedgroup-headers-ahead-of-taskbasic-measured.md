# 2026-11-14: the headers PedGroup.cpp reads ahead of TaskBasic.h, measured against the DWARF (solo78)

From main at f475d22bc, for #1602 (PedGroup.cpp's 27-declaration pad for
`CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks`, 5f8180, which needs `??0CTaskComplexSequence@@QAE@XZ` at 7
mod 64).

**Done:**
- Listed PedGroup.cpp's include chain up to TaskBasic.h (`/showIncludes`): 96 game headers and the RenderWare and CRT
  headers they pull in. PedGroup.cpp names 23 headers ahead of TaskBasic.h itself, so for this count only the set of
  headers reached matters, not their order or how they nest.
- Compared every class ahead of TaskBasic.h with the DWARF's, through clang's AST of both (symptom 2026-11-14-1705).
  What the original's headers have and ours lack, counting a method as 1 + its parameters: Camera.h ~134 (27 CCam and 27
  CCamera methods, 20 CCamera members, plus `CHandShaker` and `SCamColVars`), PedIntelligence.h ~36 and ~191 in classes
  (`CDecision`, `CDecisionSimple`, `CDecisionMaker`, `CDecisionMakerTypes`, `CDecisionMakerTypesFileLoader`,
  `CVehicleThreats`), pathfind.h 55, Radar.h 36 (its draw functions take other parameters on mobile), Physical.h 34,
  Ped.h 27, Quaternion.h 26, Vehicle.h 25, AnimBlendAssociation.h 20, PedGroup.h 18, and 1 to 15 in 33 more headers:
  about 634 in all, and 76 that ours has and the original's lacks (mostly `_pad` fields), before free functions,
  enumerators, globals and inline bodies' locals, which aren't compared. On top of that the original's PedGroup.h needs
  PedAttractor.h, where the DWARF puts `CPedTaskPair` (PedGroup.h uses it by value); ours defines it in PedGroup.h.
- Measured with `il-dump.py` (the constructor's number with no pad, mod 64): main 44. With PedAttractor.h read ahead of
  PedGroup.h (it brings `<vector>`): 46 (+7746 symbols). With PedGroup.h's own DWARF-shown members added (the six
  derived allocators' destructors, which PC has at 5f6460 and on; the static classes' constructors and destructors;
  `CPedGroupMembership::operator=`; `GetPrimaryTaskAllocator` and `GetEventResponseTaskAllocator`; `_pad2d1` dropped):
  13. Both together: 15. None is 7, and every one moves each other file that includes the header, so nothing was kept.

**Learned:** the window is one value out of 64 and sits behind about 34,000 symbols, of which our headers are some
hundreds short in ways the DWARF shows and more it can't (unused enums, free declarations, inline bodies, and which
headers the original PedGroup.cpp named). A subset of DWARF-backed declarations that happened to land on 7 would be
a pad by another name. The pad stays a FAKEMATCH and #1602 stays open.

**Next:** the pad can only go once the headers ahead of TaskBasic.h are complete; the list above says where the
biggest gaps are (Camera.h, PedIntelligence.h's decision makers, pathfind.h). Each of those is shared and moves the
Stats, train and Camera pads, so it's a header-completion job, not a #1602 one.
