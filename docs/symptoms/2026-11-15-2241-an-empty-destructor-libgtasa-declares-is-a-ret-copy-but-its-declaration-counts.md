# An empty destructor libGTASA declares is a bare `ret` copy, but even its declaration moves the counts

Family: calls

**Symptom:** an unreferenced 16-byte `ret` in a file's run of inline copies, right after a constructor's copy or just
ahead of a member's destructor copy, in a class of plain data that our header gives no destructor.

**Try:** list the `DW_TAG_subprogram` declarations named `~Class` in libGTASA's DWARF that have no `DW_AT_artificial`
(a user-declared destructor; clang leaves a trivial implicit one out). clang emits no `DW_TAG_inlined_subroutine` for an
empty body, so the inlined-call scans (2026-11-15-2038) never see these. Two found:

- `CPedDamageResponse::~CPedDamageResponse` (Events.h:619, between the constructor at 616 and SetDamageCalculated at
  620): `~CPedDamageResponse() {}` compares as matching at 4abc90, emitted right after the constructor's copy (4abc70)
  by CEventDamage's member.
- `CAutoPilot::~CAutoPilot` (AutoPilot.h:243; Android's autopilot.h:235 has `~CAutoPilot() {}`): it compares as matching
  at 6d0a00, in Vehicle.cpp's copies just ahead of `~CAEVehicleAudioEntity` (CVehicle's destructor destroys AutoPilot
  before its audio entity).

**Cost:** neither could be accepted. The in-class body of `~CPedDamageResponse` moves PedGroup.cpp's `CTaskComplexSequence`
constructor in `AllocateDefaultTasks` (5f8180) from 7 to 13 mod 64. `~CAutoPilot` in the class flips 518500, 51a740 and
5f8180. The declaration alone, `~CAutoPilot();` in the header with the inline body in Vehicle.cpp, still flips three
(51a740, Stats.cpp's 55a780 and 5f8180), so here it isn't only the body that counts. A body outside the header won't
work for `~CPedDamageResponse` anyway, as TaskBasic.cpp's `CPedDamageResponse` locals would call it.
