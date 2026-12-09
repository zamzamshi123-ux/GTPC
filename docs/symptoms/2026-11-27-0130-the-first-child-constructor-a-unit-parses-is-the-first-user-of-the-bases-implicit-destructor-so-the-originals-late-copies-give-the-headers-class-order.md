# The first child constructor a unit parses is the first user of the base's implicit destructor, so the original's late copies give the header's class order

Family: classes

**Symptom:** one task's in-class constructor, IsInterruptable and Clone copies come late in the original's run of a
unit, while its sibling classes' copies are all at the head, and a function that news that task is held a pass.
In ours every sibling is a head copy and the function comes out in the first pass. TaskBasic.cpp's
CTaskComplexHitResponse::CreateFirstSubTask (638040) is held right after its class's `??_G` in the original, and
CTaskSimpleHitFromFront's `??0`, IsInterruptable and Clone are at 637250-637290, after the Clone batch. HitFromBack,
Left and Right and the HitByGun tasks are head copies (62ec60-62f120).

**Try:** order the header's classes so that the child whose copies are late is the first one the unit parses. hlb
(#4219, 2026-11-27, merged 01:34Z; audit aud95 pending) found the mechanism:
- CTaskSimpleRunAnim's destructor is implicit, in ours and in libGTASA (DWARF: artificial). Every
  CTaskSimpleRunAnim child's in-class constructor uses it (the vtable, the EH state).
- By imp's R3/R4 rules and ccs's "any earlier inline body" rule, the first such body in the unit's IL makes
  `~CTaskSimpleRunAnim` at its place, and that constructor waits. As a used inline its copy is held, and its vtable
  members IsInterruptable and Clone come after it. Later children are in place. An *unused* in-class body still
  counts as the first user.
- Before #4219, TaskAnims.h had CTaskSimpleAbseil (:106) right after CTaskSimpleRunAnim (:86), so its unused
  constructor took that role in every reader, ahead of the hit tasks (:257 on).
- Diagnostic (not landed): `virtual ~CTaskSimpleRunAnim() {}` puts CreateFirstSubTask back in the first pass, so the
  implicit destructor is the hold.

#4219 moved CTaskSimpleAbseil after the hit tasks, with ScratchHead and UseAtm ahead of it, which is libGTASA's
TaskAnims.h order (its :400-414). Main's TaskAnims.h now has HitFromFront at :246, the comment at :392, ScratchHead at
:398, UseAtm at :411 and Abseil at :422. HitFromFront becomes TaskBasic's first child. In
TaskEmergencyServices.cpp the Abseil constructor is then a later user, so its copy is at the head (6586a0) as in the
original, which frees CTaskComplexUseSwatRope::CreateSubTask; that also needs CreateSubTask after ControlSubTask, where
libGTASA defines it (libGTASA's TaskEmergencyServices.cpp :1569). TaskBasic 1 to 0 (own plus copies 10 to 6),
TaskEmergencyServices 1 to 0 (4 to 1), script8.cpp's own plus copies 37 to 28, and `.rdata` objects laid out as the
original's 309 to 311 of 333.

So which child's copies are late tells which class the original's header declared first. Look for it wherever a base
has an implicit non-trivial destructor and several inline children. CTaskSimpleRunTimedAnim's children (HandsUp, Chat,
...) are the next candidates (hlb).
