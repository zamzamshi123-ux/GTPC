# 2026-12-04: (num3) the automobile's damage choices named (#4452)

Automobile.cpp has the most non-float literals of the vehicle files. Most of its bits and numbers are random chances
and counts that already had comments; the ones with a meaning get names here.

## Done

- `Automobile.h`: VehicleDamage's nDamageChoices bits, the pieces a bumper's hit spreads to (`DAMAGE_CHOICE_BONNET`,
  `_WINDSCREEN`, `_FRONT_LEFT_WING`, `_FRONT_RIGHT_WING`, `_BOOT`, `_REAR_LEFT_DOOR`, `_REAR_RIGHT_DOOR`), invented and
  marked `real name unknown` (Android has the literals). The comments that listed the bits now point at the names.
- DamageMgr.h's `MAX_WHEELS` for ProcessControl's suspension loop and ProcessAI's on-rails wheel counts.

`tools/bare-literals.py --file Vehicles/Automobile.cpp`: 705 → 692 counted.

## Decided

- The random chances (`& 3`, `% 10`), the siren cycle and the pad shakes stay bare: one use each, as Android writes
  them. `#define`s and existing names only, no new includes. Same bytes.
