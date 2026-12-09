# 2026-11-19: dat1, Vehicle.cpp's `.data` and nine files' `.rdata` in the original's order (#2746)

**Done:**
- **Camera.h ahead of handlingMgr.h** in Heli.cpp, door.cpp, boat.cpp, Trailer.cpp, train.cpp, QuadBike.cpp and
  script7.cpp. Two things in the original show the order:
  - its `.rdata` has `MAX_HORIZ_MOUSE_ACCEL` (0.005f) ahead of handlingMgr.h's 3.6f and 50.0f;
  - its initialisers have `MIN_HORIZONTAL_ACCEL`'s first (8538a0 in Heli.cpp, for instance).

  Each file had handlingMgr.h's constants first, through its own header. With the include first, the sections and
  the initialisers' `.CRT$XCU` entries come out as the original's.
- **QuadBike.cpp:** the `QUAD_INAIR_*` constants are at Android's place, after ProcessControl, ahead of PC's mouse
  steering constants, as the original's `.rdata` has them (871acc).
- **TaskSecondary.cpp:** `DUCK_MIN_MOVE_SPEED` is defined by `CTaskSimpleDuck::SetMoveAnim` (its DWARF line, 1979), after
  `ms_nLengthOfDuck` (870a8c, 870a90).
- **TaskAttack.cpp:**
  - the `PISTOL_AIM_*` limits are ahead of `FIRE_GUN_TWEAK_SHOTPOS_Z` (DWARF lines 2302 and 3296; `.rdata` 86d61c-86d628);
  - `CHAIN_COUNT_LIMIT` is ahead of `DEFAULT_FIGHT_ATTACK_PERIOD` (DWARF 1517, ahead of `FIGHT_CONTROL_TIME_TO_IDLE`'s 1972;
    `.data` 8d2e48).
- **TaskBasic.cpp** defines Android's `CTaskSimpleStandStill::ms_iStandStillTime = 20000` (86db24) and
  `CTaskComplexUsePairedAttractor::ms_iUseAttractorAloneTime = 10000` (86db34). The second is declared in TaskBasic.h,
  as in Android's. Nothing on PC reads either, but the original's `.rdata` has both.
- **Vehicle.cpp's `.data`** (8d3498-8d3670) is one block, in Android's line order:
  - CVehicle's `WHEELSPIN_*`, `m_fAirResistanceMult` and the rail track resistances (defined at last);
  - the burst values;
  - Android's `CAR_NOS_EXTRA_SKID_LOSS`;
  - the bike's, autogyro's and rotor's values;
  - Android's `fSpeedMult[6]` and `fDamagePosSpeedShift`;
  - the driving animations;
  - Android's `DIFF_*`/`ROT_DAMP_*` (the ones whose value isn't 0);
  - then the gun positions, at their old place.

  `fDoExtraGasCar` and `fDoExhaustLimitCar` are AddExhaustParticles' statics. The original has them among the
  functions' statics (8d367c, 8d3680), not in the file's own section, and Android's is that function's local.
- `data-rows.py rdata`, build, `data-rows.py data` placed all of these. They also placed:
  - osw.cpp's header constants (874748);
  - the `.CRT$XCU` entries of the reordered files' initialisers (8a43f0, 8a552c-8a56ac).

`asm/data`: 0x276d bytes in 77 files to 0x23c1 in 69; `asm/rdata`: 0x1c3e in 94 to 0x1a56 in 82 (data-coverage.py, after merging main with dat2's #3485 and #3491; data-rows.py also placed the `.CRT$XCU` entries and darkel.cpp's header constants that those made ready).

**Tried and dropped:** Android's handlingMgr.h has `GAME_AIR_RESISTANCE_MASS` after `GAME_VELOCITY_CONST`, and the
original's `.rdata` agrees (handlingMgr.cpp's 3.6f, 50.0f, 1000.0f). One more constant in the header moves
Process_DW_BirdyCam (51b850) off its count, though, so the per-file copies stay. Bike.cpp's and handlingMgr.cpp's
`.rdata` need it.

**Left (`.data`/`.rdata` whose order still differs):**
- Camera.cpp: count-fragile; its `M16_1STPERSON_*`/`CAM_2PLAYER_COLSWING_*` constants would have to move ahead of the
  two-player ones.
- Ped.cpp: the original has one more 0.9f, `PED_SLOPE_PITCH_RATE_SLOW` probably, that nothing reads.
- PedAttractor, PedIntelligence, Stats (left alone), TaskCollisionResponse (`ms_fMinVertDamageImpulse`'s code reads
  another 3.0f), Bike and handlingMgr (`GAME_AIR_RESISTANCE_MASS`), PostEffects.
- Automobile.cpp's `.data`: next. `BONNET_DRAG_MULT` is ProcessSwingingDoor's static (8d31cc, among the functions'
  statics), the CVectors come after the scalars, and Android's `MOVE_UNDERWATER_*`, `nTestRotateAxis` and
  `DOZER_COL_PIVOT` are missing.
