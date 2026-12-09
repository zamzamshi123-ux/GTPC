# 2026-11-07: TaskAttack.cpp, CTaskComplexKillPedOnFoot to CTaskComplexDestroyCarArmed

**Done:** part 3 of #254, building on #982 and #1000: `CTaskComplexKillPedOnFoot` (with `AbortIK` at `620f50`),
`CTaskComplexKillPedOnFootStealth`, `CTaskComplexKillPedOnFootMelee`, `CTaskComplexDestroyCar`,
`CTaskComplexDestroyCarMelee` and `CTaskComplexDestroyCarArmed`: 59 of their 62 functions match. Three are drafts, each
with one difference left: `CTaskComplexKillPedOnFoot::CreateNextSubTask` and `CTaskComplexDestroyCarArmed::CreateNextSubTask`
(register allocation only), and `CTaskComplexKillPedOnFoot::CreateFirstSubTask` (`CPedType::IsGangType` inlined, where
the original calls its out-of-line copy).

**Learned:**
- `625e70`, labelled `CTaskComplexDestroyCarArmed::CalculateSearchPositionAndRanges`, is
  `CTaskComplexKillPedOnFoot::CreateSubTask` (only KillPedOnFoot's functions call it); `621190`, labelled
  `CTaskComplexRoadRage`'s constructor, is `CTaskComplexKillPedOnFootArmed`'s (five arguments, the `0x5c` new in
  `CreateSubTask`). Both labels were renamed to their Itanium names, as were DestroyCar's and DestroyCarArmed's
  `__clone`/`__getId`, which failed the name check.
- PC differs from Android in places the asm decides: DestroyCar's `CreateFirstSubTask` calls `CreateSubTask(TASK_FINISHED)`
  for a missing vehicle, the melee `CreateFirstSubTask`s compare against the arrive range, several `CreateNextSubTask`s
  have a `TASK_FINISHED` (or `TASK_COMPLEX_SIGNAL_AT_PED`) case of their own, a few `CreateSubTask`s have a hidden
  `TASK_FINISHED` case that splits their compare tree, and `CTaskComplexDestroyCarArmed`'s constructor registers the
  argument's address rather than the member's.
- `sub_61C630` is `CTaskSimpleFight::GetRange` (Android's `GetAttackRange` body), which `CTaskComplexKillPedOnFootMelee::
  CalculateSearchPositionAndRanges` inlines. It's defined here but left to whoever takes `CTaskSimpleFight`.
- Three new symptoms (`docs/symptoms/2026-11-07-1833-*`): `CreateSubTask` inlined at constant call sites, a float local
  computed at its single use, and `MAX`'s operand order.
- The usual fixes did the rest: no `== true` on bool calls, Android's `else` arm written first, `if`/`else` for a `?:`
  that picks the call, per-case `return`s in `CreateSubTask`, `p = ...; break;` with one exit, the seek-entity
  template's static radii, and an `if` chain where Android has a `switch`.

**Decided:**
- `eFiringTasks` is in `TaskAttack.cpp`, not the header, while `TaskGoTo.cpp` (#52's branch) has a local copy of its
  values that would clash.
- `CCarEnterExit::IsVehicleHealthy`/`IsPedHealthy` are #31's lines, copied exactly.
- `CWeapon::m_nAmmoTotal` is read directly instead of adding Android's `GetWeaponAmmoTotal` to the contested `Weapon.h`.

**Next:** still free in #254: CEventVehicleDamageWeapon and the functions before `CTaskSimpleFight`, `CTaskSimpleFight`,
`CTaskSimpleFightingControl`, `CTaskSimpleUseGun`, `CTaskSimpleGunControl` (with `sub_61F5E0`),
`CTaskComplexKillPedOnFootArmed`, `CTaskSimpleGangDriveBy`, and the inline copies at 62eb70–62ec50.
