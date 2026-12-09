# 2026-11-30: (mwep) magic numbers: weapons (#4499, part of #4452)

## Done

- The pools and tables as named sizes, in their headers:
  - `MAX_BULLETS` (8), `MAX_SHOTS` (100), `MAX_PROJECTILES` (32), `MAX_EXPLOSIONS` (16), `NUM_CROSSHAIRS` (2);
  - `NUM_SHOT_RAND_VALUES` (20), `NUM_EXPLOSION_FUEL_JETS` (3);
  - `NUM_WEAPON_INFOS` (80) and `NUM_WEAPON_AIM_OFFSETS` (21) are written from the enums they come from:
    `WEAPONTYPE_LAST_WEAPONTYPE + 3 * NUM_WEAPON_TYPES_WITH_SKILL`, and the attack anim groups from the python's to the
    spray can's. Init_overlay.cpp's CWeaponInfo::Initialise uses them too.
- Timers: the bullets', the projectiles' and the explosions' lifetimes, GetWeaponReloadTime's times, the camera's and
  the car's times between shots, the heat seeker's lock-on time, the crosshair's clear time, the drive-by's fire time
  and CVehicle's fixed machine guns' clip, reload, fire time, damage and range.
- Tuning: each explosion type's radius and force, the throw speed, the rockets' speeds, accelerations and top speed,
  the shots' slow-down and growth, the teargas's gas time and radius, the bullet's world limit and its damage to
  objects (smash and hit), the point-blank damage, the photograph range and the heat seekers' target tolerance.
- Already named and now used: `CEntityScanner::MAX_NUM_ENTITIES` (ShotInfo's 16 nearby peds) and `MCOMBO_UNARMED_1`
  (CWeaponInfo::Initialise's default combo, 4).

About 188 literals. Every new name is invented and marked `// real name unknown`: Android has only the literals.

## Decided

- The weapon, fire-type and skill values were already Android's enums in these files; no bare weapon type was left.
- Left as they are: the fx magnitudes (blood, bullet impacts, gunshells, point lights, bullet traces), the pad shakes,
  the drive-by origin offsets, the auto-aim distance sentinels (10000 and 9000) and TargetWeaponRangeMultiplier's
  factors. gFireManager.StartFire's size, life and generations (0.8f, 7000, 100) belong to Fire.h, and
  CheckForShootingVehicleOccupant's 8 passengers to Vehicle.h, so they're left to those subsystems.
