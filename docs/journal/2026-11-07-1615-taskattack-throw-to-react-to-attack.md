# 2026-11-07: TaskAttack.cpp, CTaskSimpleThrowProjectile to CTaskComplexReactToAttack

**Done:** part 2 of #254, building on #982 (part 1): `CTaskSimpleThrowProjectile`, `CTaskSimpleThrowControl`,
`CTaskSimpleBeKickedOnGround`, `CTaskSimpleBeHitWhileMoving`, `CTaskSimpleChoking`, `CTaskSimpleBeHit` and
`CTaskComplexReactToAttack`, all 63 of their functions, vtables included, with no drafts.

**Learned:**
- The asm's labels had `CTaskSimpleThrowControl`'s constructor, destructors, `Clone` and vtable under
  `CTaskSimpleThrowProjectile`'s Itanium names, and `CTaskSimpleThrowProjectile`'s under `CTaskSimpleThrowProjectile__*`
  (its getId returns 1018, `TASK_SIMPLE_THROW`; the other's 1021). They were renamed, ThrowControl's first.
- The original calls `operator!=(CVector, CVector)` out of line (`509760`), which is `!(v1 == v2)` as in Android; #52's line
  for `Vector.h` is copied here, and `try-func.py --all` stays clean with it.
- PC's `CTaskSimpleBeHitWhileMoving::StartAnim` has an `ANIM_STD_NUM` test Android lacks: for a player it falls back to
  the roll-out anims.
- Four new symptoms (`docs/symptoms/2026-11-07-1615-*`): a compare tree that shows a hidden `case`, a float loaded then
  replaced, a constant kept in a register for two comparisons, and a `return true` laid out after the epilogue.
- Elsewhere the fixes were the usual ones: operand order of a `!=`, an early `return` instead of an `else`, `if`/`else`
  for a `?:` that assigns, a `switch` where Android has an `if` chain, and Android's `else` arm written first.

**Decided:**
- `meleeData`, `CTaskSimpleBeHit__*`, `CTaskChoke__updateChoke` and `CTask_Choke_86D820__constructor` were renamed to their
  Itanium names (`_ZN16CTaskSimpleFight12m_aComboDataE` and so on), as name-like labels fail the name check.
- Header lines other open PRs add (Pad's stick and d-pad getters, `CTaskSimpleFight`, `GetTaskFighting`'s type,
  `GetTaskThrow`, `TASK_SIMPLE_THROW`, `Ped.h`'s 0x734 split) are copied from them exactly.

**Next:** the rest of #254 is free: CEventVehicleDamageWeapon and the functions before `CTaskSimpleFight`,
`CTaskSimpleFight`, `CTaskSimpleFightingControl`, `CTaskSimpleUseGun`, `CTaskSimpleGunControl`, `CTaskComplexKillPedOnFoot`
through `CTaskComplexDestroyCarArmed`, `CTaskSimpleGangDriveBy`, and the inline copies at 62eb70–62ec50.
