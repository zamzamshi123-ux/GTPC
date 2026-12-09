# 2026-11-07: TaskGangs.cpp, the lean, pass, join and prostitute tasks

**Done:** five more whole classes of #259, on #968's branch: `CTaskGoToVehicleAndLean` (with `DoTidyUp` and `CalcTargetPos`,
660f60 and 664770), `CTaskLeanOnVehicle` (with `FinishAnimCB`, 661160), `CTaskComplexPassObject` (with `AbortIK`, 661290),
`CTaskComplexGangJoinRespond` and `CTaskComplexProstituteSolicit` (with `GetRidOfPlayerProstitute`, 661d30). 49 of their 50
functions match; `CTaskComplexProstituteSolicit::ControlSubTask` is a draft.

**Learned (PC against Android):**

- `CPlaceable::GetRight` is inline, as `if (m_pMat) return ...; return ...;` (symptom file).
- `CTaskComplexProstituteSolicit`'s `CreateSubTask` uses the XYOffset seek's three statics, not Android's `1.0f, 2.0f, 2.0f`,
  as `CTaskGangHasslePed` does; its `CMessages::AddMessage` calls have no key; `ms_fTimeStep` goes through
  `GetTimeElapsedInMilliseconds`; the cheat it checks is PC's 90 (`PIMP_CHEAT`); and `IsTaskValid` tests
  `m_nMaxPassengers < 1`.
- `CTaskLeanOnVehicle::ProcessPed` and `CTaskComplexPassObject::CreateFirstSubTask` needed `if` chains where Android has a
  `switch` and a `?:` (symptom file for the first).
- `GlobalSpeechContexts.h`'s values are PC's: this file now includes it instead of defining contexts itself.

**Decided:** `CTaskGangHassleVehicle::ControlSubTask` stays in asm: `CTaskSimpleFight` and `CCollision::ProcessColModels`
are still in open PRs (#947, #952).

**Next:** `CTaskComplexGangLeader`, `CTaskComplexGangFollower` and `CTaskSimpleGoToPointFine` (their constructors are in
#258's released range), and the XYOffset seek instance at 86fbb4 with its helpers.
