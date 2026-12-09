# 2026-11-08: PedIntelligence.cpp part three

**Done:** 41 of #55's functions match, from Android's `Code/Peds/PedIntelligence.cpp`, on top of parts one and two (#963,
#1040):

- `CPedIntelligence`'s constructor, destructor, `ProcessFirst`, `Process`, `ProcessStaticCounter`,
  `SortAndStaggerAllPedsEventScannerTimers`, `IsInSeeingRange(CEntity *)`, `CanSeeEntityWithLights`, its pool
  `operator new`/`delete` (both forms), and the `CPool<CPedIntelligence>` copies (`GetReference`, `SetNotFreeAt`, `New`
  both forms, `Delete`);
- `CEventScanner`'s constructor, `ScanForEventsNow` and `ScanForEvents`;
- the ped and object potential-collision scanners, the inline constructors and destructors of the vehicle, ped and object
  scanners, and the acquaintance scanner's `ScanForPedAcquaintanceEvents`, `FindClosestAcquaintance` and
  `ScanAcquaintanceTypes`;
- `CDecisionMakerTypes`' two `MakeDecision`s, `AddDecisionMaker` and `CopyDecisionMaker`, `CDecisionMaker`'s `AddDecision`
  and `MakeDecision` copies, and `CDecisionMakerTypesFileLoader`'s `LoadDecisionMaker` (both), `UnloadDecisionMaker` and
  `ReStart`.

Three drafts: `CInterestingEvents::ScanForNearbyEntities` (one float sum's operand order), `CAttractorScanner::
ScanForAttractorsInRange` (an inlining decision and the frame) and `CPedAcquaintanceScanner::AddAcquaintanceEvent` (an
inlining decision and a shrink-wrapped prologue). Each comment says what differs and what was tried.

**Learned (PC against Android):**

- `CMentalState` keeps its healths in bytes (0x10-0x13) and `m_bInCarLastTime` at 0x14; `CEventScanner` is laid out to its
  end (0xd4). `CDecisionMakerTypes` has the two group decision makers at 0xde88 and 0xe824 as on Android, but
  `AddDecisionMaker` and the file loader's `LoadDecisionMaker` have no `indexToReplace` (callers push three arguments).
- `_ZN19CDecisionMakerTypesC2Ev` (`4650a0`) is really `CDecisionMaker::CDecisionMaker`: the name check accepts it, as the
  class name is inside the label.
- `ScanForPedPotentialCollisionEvents` reads 0.25 and 0.923 from constants of its own beside `fTooCloseToQuitDistSqr`
  (0.25's literal is elsewhere), so they're function statics named after their labels; its 0.01 is a literal.
- Three findings are in `docs/symptoms/` (destructors that store the vtable, unwind states, an alias costing a register).

**Left:** `ScanForCollisionEvents` (`604500`, 0xe00 bytes: PC's flow differs from Android's in many places, such as a
trailer test through `+0x4c4` and extra hit-speed tests; not attempted). `6082e0`-`608320` are `PedTaskRecord.cpp`'s
used inlines (`CPedScriptedTaskRecordData`'s destructor, `CPedIntelligence::HasTaskSecondary`'s and `HasEvent`'s copies),
which belong to that file's chunk. Also free in #55: `TestPedStuck`, `ScanForEntitiesInRange`, the attractor functions
`5fffd0`-`6002f0` and `CMentalState::Process` (`6008a0`).
