# 2026-11-09: Events.cpp's AffectsPed functions and copies (#36)

**Done:** six Events.cpp functions from Android's source match: `CEventVehicleToSteal::AffectsPed`,
`CEventScriptCommand::GetEventPriority`, `CEventAreaCodes::AffectsPed` and `TakesPriorityOver`,
`CEventEscalator::AffectsPed` and `CEventSoundQuiet::AffectsPed`. `CEventDamage::From` and `IsSameEventForAI`, whose
source was already there but unrecorded, match too, with three copies other files already emit:
`CPedDamageResponseCalculator`'s destructor (Events.cpp) and `CEventHealthLow`'s constructor and destructor
(PedIntelligence.cpp). `CEventInAir::AffectsPed` and `CEventGunAimedAt::AffectsPed` are drafts.

**Learned:** Android's `||` in a `return false` test puts the shared failure block last, where the original has it in
line: one `if` per test fixed four functions
([symptom](../decompiling.md#conditions-switches-and-branch-layout-flow)). Labels written
`Class__Method` or cut short aren't read by `c++filt`, which hid these copies from earlier scans
([symptom](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)).

**Left:** the rest of #36, as before. The two drafts say what differs.
