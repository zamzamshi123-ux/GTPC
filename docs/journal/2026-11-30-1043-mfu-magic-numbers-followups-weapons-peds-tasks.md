# 2026-11-30: (mfu) magic numbers, follow-ups: weapons, peds, tasks and events (#4537, part of #4452)

## Done

The subsystem PRs named these values in their own headers and left other subsystems' call sites as literals until both
were in main. These are the weapons', peds', tasks' and event handler's call sites, switched to the merged names:

- Fire.h (#4526): `FIRE_DEFAULT_SIZE`, `FIRE_ENTITY_BURN_TIME` and `FIRE_DEFAULT_GENERATIONS` in the flamethrower's
  `StartFire(…, 0.8f, 1, 7000, 100)` (BulletInfo, ShotInfo); `FIRE_DEFAULT_SIZE` in Explosion.cpp's place fires;
  `FIRE_SPREAD_MAX_DOWN_DIST` in Explosion.cpp's creeping fire (`TryToStartFireAtCoors(…, 10.0f)`, set 2.0f up like a
  spreading fire).
- fxSystem.h (#4527): `FX_NO_ZROT`, `FX_LIGHT_MULT_FULL` and `FX_LIGHT_MULT_LIMIT` in the AddParticle calls of Ped,
  Weapon, ProjectileInfo and TaskPlayer (9 calls). TaskPlayer.h's `SWIM_FX_LIGHT_MULT` and `SWIM_FX_LIGHT_MULT_LIMIT`
  (#4530) were the same two arguments under a second name, so they go, and their comment points at fxSystem.h's.
- Vehicle.h (#4504): `MAX_PASSENGERS` in Weapon.cpp's `passenger_loop < 8` and TaskCar.cpp's `i < 8`.
- Weapon.h (#4506): `WEAPON_MAX_AMMO` in Ped.cpp's three `MIN(…, 99999)` ammo caps.
- Ped.h (#4528): `NUM_WEAPON_SLOTS` in TaskAttack's two `< 13` loops over m_WeaponSlots.
- population.h (#4528): `POP_PED_CREATION_MIN_DIST` in PedGroup.cpp's three `PedCreationDistMultiplier() * 42.5f`.
- DamageMgr.h (#4510): `DT_ENGINE_ON_FIRE` in TaskCarAccessories' engine status 225.
- Object.h (#4532): `MAX_TEMP_OBJECTS` in TaskAnims' `nNoTempObjects + 1 >= 150`.
- ColPoint.h (#4534): `MAX_COLLISION_POINTS` for the `[32]` col point arrays in Ped, pedplacement, Population (two) and
  TaskJumpFall.
- TaskGangs.h (#4518): `GANG_HASSLE_EYE_UP` for EventHandler.cpp's `CTaskGangHasslePed(pSexyPed, 0, …)`.

About 48 literals. No new define and no new `#include`: every file already reached the header through its own
include lines before the use.

## Decided

- A name is used only where the value is the same quantity: Explosion.cpp's `GetRandomNumberInRange(0.8f, 1.2f) *
  7000.0f` (a place fire's time) and the generations `1`/`3` stay literals.
- Left for later, with no name in main yet: TaskAttack's `IsWeaponFlagSet(0x40000)` (WeaponInfo.h), the local
  directions 0..3 (TaskBasic.h's `PED_LOCAL_DIR_*` would have to move to Ped.h), Pad.h's stick range 128.0f and
  MeleeAttackJustDown's results, Physical.h's gravity 0.008f.
- Long calls are re-wrapped at 120 columns.
