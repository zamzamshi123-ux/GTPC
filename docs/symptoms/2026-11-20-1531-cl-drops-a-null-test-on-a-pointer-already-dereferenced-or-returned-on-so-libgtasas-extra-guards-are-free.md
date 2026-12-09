# cl drops a NULL test on a pointer already dereferenced or returned on, so libGTASA's extra guards are free

Family: flow

**Symptom:** libGTASA has a `cmp`/`cbz` on a pointer, and the rows put the statement after it one level deeper, where
PC's code has no test (the pointer was read through earlier, or the function returned on NULL at the top) and ours
has no `if`.

**Try:** write libGTASA's test. Clang keeps it, cl 13 folds it away, so the bytes don't change and the rows' depth
comes back (nst #3602):

- `CProjectileInfo::RemoveProjectile` (7388f0): the molotov arm has `cmp r4, #0; beq` on pProj at 681:6 and the call
  at 682:16, a level deeper; pProj is dereferenced in the line before:

  ```cpp
  CExplosion::AddExplosion(NULL, pProjInfo->m_pEntProjectileOwner, EXP_TYPE_MOLOTOV, pProj->GetPosition(), 0,
                           true, -1.0f, false);
  if (pProj)
      AudioEngine.ReportObjectDestruction(pProj);
  ```

- `CTaskSimpleFightingControl::ProcessPed` (62a0a0): libGTASA's cbz on pTaskFight is at 2052:16 (the `&&`), the combo
  compare at 2052:5, and its NULL path skips ControlFight at depth 2 (2063:28). `pTaskFight->GetRange()` is read
  earlier, and the function returned on a NULL GetTaskSecondaryAttack() at the top, so cl drops both tests:

  ```cpp
  if (pTaskFight && pTaskFight->GetCurrentCombo() <= MCOMBO_MOVE)
  {
      ...
  }
  if (pTaskFight)
      pTaskFight->ControlFight(m_pTargetEntity, nCommand);
  ```

  Android's single `if (pTaskFight) {...}` round both also gave the same bytes, but puts the combo test a level deeper,
  against 2052:5.

VC6 does the same for RenderWare code
([11-13-1331](2026-11-13-1331-vc6-a-null-test-kept-on-a-pointer-already-read-through-is-the-read-spelled-out-again.md)).
A folded test can still change an inline's weight
([11-11-1642](2026-11-11-1642-a-folded-repeat-of-a-null-test-keeps-the-call-after-it-out-of-line.md)), so measure.
