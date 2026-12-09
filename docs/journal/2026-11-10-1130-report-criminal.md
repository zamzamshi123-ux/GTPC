# CEventDamage::ReportCriminalEvent

## Done

- `CEventDamage::ReportCriminalEvent` (`4b3440`, #36) matches. The shooting test is `<= WEAPONTYPE_DETONATOR || == WEAPONTYPE_SPRAYCAN`, which is the original's two compares, rather than Android's `<= WEAPONTYPE_SPRAYCAN`. See the symptom note.

## Next

- Events drafts left: `CInformFriendsEventQueue::Process`, `CInformGroupEventQueue::Add`, `CEventDeadPed::AffectsPed`, `CEventDamage::TakesPriorityOver`, `CEventDamage::ComputeDamageAnim`.
