# 2026-11-11: the drive mission tasks' copies, AdvanceCurrentScanCode and CPool<CPed>::GetSlot

**Done:** `CTaskComplexCarDriveMissionFleeScene`'s and `CTaskComplexCarDriveMissionKillPed`'s constructors, `Clone`,
`GetTaskType`, `??_G` and destructors (4b8920 to 4b8ad0, filed under Events.cpp, #36) match from EventHandler.cpp, with
the classes inline in TaskCar.h as Android has them. `CWorld::AdvanceCurrentScanCode` (4072e0, from Physical.cpp) and
`CPool<CPed, CCopPed>::GetSlot` (4082a0, from conversations.cpp), both SecuROM-moved and filed under streaming.cpp
(#10), are dual.

**Learned:** the constructors were declared out of line because the matched callers (`CTaskComplexStealCar::CreateSubTask`
and EventHandler.cpp's responses) call them. Inline as in Android, those callers still call them, and `Clone` inlines
them, which is what the asm has. The labels `?clone@...@@UAEPAVCTask@@@Z` and `?getId@...@@UAEI@Z` failed the name check
(they're names, not placeholders), so they were renamed to the Itanium names in asm/.

**Next:** what's left of Events.cpp is almost all unreferenced 16-byte copies with no class to tie them to, which stay in
asm, and copies only drafts emit (CEventAcquaintancePedHateBadlyLit's and CEventSeenCop's, from
`CPedAcquaintanceScanner::AddAcquaintanceEvent`).
