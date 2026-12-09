# 2026-11-30: (mcore) magic numbers: the pads, the controller config and the physics (#4543, part of #4452)

## Done

- `Core/Pad.h`:
  - the stick's full deflection `PAD_STICK_MAX` (128) and, as the float the code divides by, `PAD_STICK_RANGE` (128.0f;
    asked for by mtp and mtask), a pressed button's `PAD_BUTTON_DOWN` (255) and DirectInput's button bit
    `PAD_DI_BUTTON_DOWN` (0x80);
  - CKeyboardState's `PAD_NUM_FUNCTION_KEYS` (12) and `PAD_NUM_ASCII_KEYS` (256), CPad's `PAD_DRUNK_BUFFER_SIZE` (10)
    and `PAD_HORN_HISTORY_SIZE` (5), with their loops;
  - GetMeleeAttack's and MeleeAttackJustDown's results `PAD_MELEE_ATTACK_NONE/CIRCLE/CROSS/SQUARE/TRIANGLE` (0-4,
    asked for by mtp);
  - the shakes' range `PAD_SHAKE_MAX_DIST` (70), the train's shake `PAD_TRAIN_SHAKE_DURATION` (100) and
    `PAD_TRAIN_SHAKE_MIN_FREQ` (30), GetAnaloguePad*'s `PAD_ANALOGUE_PAD_PRESS`/`_RELEASE` (15/5) and the sniper look's
    `PAD_SNIPER_DEAD_ZONE` (35) and `PAD_SNIPER_STICK_SCALE` (128 / 93).
- `Core/controllerconfig.h`: `CONTROLLER_ACTION_NAME_LEN` (40) and the one joypad numbered another way,
  `CONTROLLER_SPECIAL_JOY_VENDOR_ID`/`_PRODUCT_ID` (0x3427/0x1190). ControllerConfig.cpp also uses the Pad.h names
  (its 255s and ±128s), and eJOY_BUTTONS for InitDefaultControlConfigJoyPad's button counts (the cases and the cap of 16).
- `Core/Physical.h`: `PHYSICAL_GRAVITY` (0.008f) and `PHYSICAL_MAX_STATIC_FRAMES` (10), both asked for by the wave-1
  agents, `PHYSICAL_MAX_COLLISION_RECORDS` (6) and the springs' `PHYSICAL_SPRING_MAX_TIMESTEP` (3). Physical.cpp also
  uses Vehicle.h's `CAR_ALARM_FITTED`/`CAR_ALARM_DURATION`, ObjectData.h's `OBJECT_INFINITE_MASS_MIN`, and
  `MAX_WHEELS`/`NUM_BIKE_WHEEL_LINES` for its wheel loops.
- Named for other owners (their uses are left to later passes): `skeleton/skeleton.h`'s `DEFAULT_SCREEN_WIDTH`/
  `_HEIGHT` (640/448, which SCREEN_SCALE_X/Y now use), `Peds/PedType.h`'s `PEDSTAT_FLAG_COWERS` (0x80) and
  `Weapons/WeaponInfo.h`'s `WEAPONINFO_PLAYS_ANIM_OUT` (0x40000).

About 260 literals. Every new name is invented (`// real name unknown`): Android has the literals, and libGTASA's DWARF
has no enumerator for them.

## Decided

- Two stick names: the int `PAD_STICK_MAX` for the stick values ControllerConfig.cpp writes and compares, and the float
  `PAD_STICK_RANGE` for the scales. One float name would turn the int compares into float ones.
- CPad's `Mode` switches (`case 3:`) stay as literals: they are the four controller configurations, with no names in
  Android or the DWARF. The look-around thresholds (100/50) stay, as their float and int forms mix in one function.
- Physical.cpp's other tuning stays: the bounce modes 1/3/4 (a local), the mass multipliers, the property-destroyed
  stats and the uproot limits.

## Next

- The rest of Core (#4543): World, Entity, Renderer, player, Wanted, Ropes; then Init_overlay, FileLoader, Stats,
  TimeCycle and the small units.
