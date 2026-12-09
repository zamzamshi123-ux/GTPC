# 2026-11-09: CPlayerRelationshipRecorder::RecordRelationshipWithPlayer

**Done:** `RecordRelationshipWithPlayer` (`61a1d0`, #251) matches with Android's source as it is, now that `CPed`,
`CPedIntelligence` and `CTaskCategories` have headers. It calls `IsKillPedTask` a second time where `IsFleePedTask` would be
expected, as the original does.

**Decided:** `sub_61A320` (stores its argument at `this + 4`) and `sub_61A330` (returns `CPools::ms_pTaskPool`) have no
references and nothing ties them to this class, so they stay in asm, and #251 stays open for them.

**Next:** more chunks.
