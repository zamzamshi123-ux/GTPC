# 2026-11-30: (mfu2) magic numbers, wave 2 follow-ups: peds, tasks and weapons (#4605, part of #4452)

## Done

Wave 2's subsystem PRs named these values in their own headers and left other subsystems' call sites as literals.
These are the peds', tasks' and weapons' call sites, switched to the merged names:

- Physical.h (#4573): `PHYSICAL_GRAVITY` for the 0.008f gravity in Ped.cpp's buoyancy (ProcessBuoyancy's force, the
  in-water test and CEventInWater's strength), TaskJumpFall's climb-grab push and the jetpack's thrust, hover, stop and
  strafe forces, and TaskPlayer's swim climb push (11 literals).
- Pad.h (#4573): `PAD_STICK_RANGE` for the `/ 128.0f` stick scales in TaskPlayer, TaskJumpFall, TaskSecondary and
  PlayerPed's turn-on-the-spot anim speed (9 literals). `PAD_MELEE_ATTACK_CIRCLE`, `_TRIANGLE` and `_SQUARE` for
  TaskPlayer's tests of MeleeAttackJustDown's result (1, 4, 3).
- PedType.h (#4573): `PEDSTAT_FLAG_COWERS` in TaskThreatResponse's `m_nStatFlags & 0x80`.
- WeaponInfo.h (#4573): `WEAPONINFO_PLAYS_ANIM_OUT` in TaskAttack's `IsWeaponFlagSet(0x40000)`; its "not named in the
  header" comment goes.
- Coronas.h (#4582): `CORONA_DEFAULT_PULL_TOWARDS_CAM` and `CORONA_DEFAULT_FADE_SPEED` in Weapon.cpp's RegisterCorona.

27 literals in 8 files. No new define and no new `#include`: every file already reached the header through its own
include lines before the use.

## Decided

- A name is used only where the value is the same quantity. The 4.0f/10.0f depths of the AddPermanentShadow calls
  (blood, Ped.cpp, TaskJumpFall, Explosion) aren't SHADOW_DEFAULT_DEPTH's 15.0f and stay; ProjectileInfo.h's
  PROJECTILE_ROCKET_ACCEL and TaskCarUtils.h's LINE_UP_GRAVITY_STEP are other headers' own defines and stay.
- TaskJumpFall's comment about how the climb-grab's 0.008f was spelled stays: it is about the value's rounding.
