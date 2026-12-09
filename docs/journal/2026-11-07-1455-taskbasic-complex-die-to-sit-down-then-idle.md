# 2026-11-07: TaskBasic.cpp, CTaskComplexDie to CTaskComplexSitDownThenIdleThenStandUp

**Done:** the second part of #239 (`Game/Task/TaskBasic.cpp`), built on the first (#969): `CTaskComplexDie`,
`CTaskSimpleDead`, `CTaskSimpleTired`, `CTaskSimpleSitDown`, `CTaskSimpleSitIdle`, `CTaskSimpleStandUp` and
`CTaskComplexSitDownThenIdleThenStandUp` (`630040`..`631790`, their clones at `636060`..`636390`, and the deleting
destructors and virtuals cl emitted later, `637910`..`637db0` and `639960`). 60 of the 62 match, from Android's source with
three changes; `CTaskComplexDie::CreateNextSubTask` and `CTaskSimpleDead::ProcessPed` are drafts.

**Learned:** see this time's files in `docs/symptoms/`: a clamp written with the bounds first, and where PC's
`CTaskComplexDie` differs from Android's. The `sub_`/`dummy_` functions in the range are Android's `StartAnim`s
(`630f70` Tired, `6379f0` SitDown, `631260` SitIdle, `631410` StandUp), `CTaskSimpleSitIdle::SetTimer` (`6311c0`),
`CTaskComplexDie::SayDeathSample` (`630100`) and `CTaskComplexSitDownThenIdleThenStandUp::CreateSubTask` (`631550`),
each in Android's source order and with its callers. `CTaskSimpleSitIdle::ProcessPed` matched with `General.h`'s
`GetRandomNumberInRange(3000, 8000)`: with constant bounds both of its forms fold alike, as the earlier note says.
`CTaskSimpleDead::ProcessPed`'s 16-ped loop comes out unrolled by 8 from a plain `for`, as in the original.

**Decided:**
- The `Clone` and `GetTaskType` labels of the seven classes (`CTaskComplexDie__clone`, `...__getId`) were renamed across
  `asm/` to Itanium names, and `6305e0`'s, which named `CTaskComplexDie::MakeAbortable`, to `CTaskSimpleDead`'s.
- `CPedIntelligence` now declares `CPedScanner m_pedScanner` at 0x124 (as main's `CVehicleScanner`, its entities at
  0x0c), for `GetClosestPedInRange`; #55's fuller scanner classes will replace it. `CPed` has `m_vecGroundOffset` and
  `m_vecGroundNormal` at 0x56c and 0x578, and `CTaskComplexFallToDeath` is declared in `TaskJumpFall.h` (0x24 bytes).
- The two drafts differ in register allocation only (`ProcessPed`), or in where one return value lives
  (`CreateNextSubTask`); their comments list what was tried.

**Next:** the rest of the chunk is free, from `CTask_86DF98` (`631790`) on, its clones from `636410` and virtuals from
`637f60`, and `5f6710`..`5f6930`.
