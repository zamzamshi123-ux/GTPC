# 2026-11-08: PedIntelligence.cpp, part four

**Done:** the rest of #55 that was free, on top of #963/#1040/#1059. Matched: `CEntityScanner::ScanForEntitiesInRange`,
`CAttractorScanner::AddEffect`, `GetNearestAttractorInRange` and `GetClosestAttractorOfType` (6002F0, named from its script
caller's nine arguments and Android's file order), `CMentalState::Process` (6008A0), `CPedStuckChecker::TestPedStuck`
(with FAKEMATCH #1067), and part three's `ScanForAttractorsInRange` draft. `CCollisionEventScanner::ScanForCollisionEvents`
is a draft, one byte short, with its differences in its comment. Left: the drafts `ScanForNearbyEntities` and
`AddAcquaintanceEvent` (not retried), and the edge runs at 4634C0 and 4ABE60, which are other files' used-inline copies.

**Learned:** four symptoms (an inline's result in a local keeps it out of line; a dead store to an address-taken local
stays while its scope runs past a call; bool accessors read their bit with `shr`; a bool set in an `if` isn't a `sete`).
Two functions here store a value into a stack slot that nothing reads (TestPedStuck's `m_pPlayerData`, and
ScanForCollisionEvents' `&m_vecMoveSpeed` in its last hit-speed arm): neither Android nor the asm says what the original
statement was. PC keeps CMentalState's healths in bytes, so its car-health tests against 600 can never pass.

**Decided:** `CTickCounter::Tick` and `CEffectUserList::IsUserType` take the forms their copies show; the four health and
anger events get Android's empty virtual destructors; three name-like labels (`CEventHealthLow__getId`,
`CEventHealthLow__getPriority`, `CEventScriptedAttractor__getId`) take their Itanium names so the vtable name checks pass.

**Next:** ScanForCollisionEvents' last hit-speed arm (what stores `&m_vecMoveSpeed`), then its event arguments' registers.
AddAcquaintanceEvent and ScanForNearbyEntities as part three's comments describe.
