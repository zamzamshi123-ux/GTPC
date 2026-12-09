# 2026-11-19: dat1, Automobile.cpp's `.data` in the original's order (#2746)

**Done:**
- **Automobile.cpp's own `.data`** (8d3138-8d31b0) is one block at the top of the file, in the original's order:
  - `CAR_BALANCE_MULT`, the tow truck's hoist limits, its rotation and wire length, then `DEFAULT_COLLISION_EXTENDLIMIT`.
    Android has the last one ahead of the rotation; the exe has it after;
  - the front damage magnitudes;
  - Android's `MOVE_UNDERWATER_CAR_COB` (-0.3f), `MOVE_UNDERWATER_BUBBLE_MOVESPDSQR` (0.02f) and `nTestRotateAxis` (1).
    Nothing on PC reads them;
  - `fBurstForceMult`, `TIGER_GUNFIRE_RATE`, `ROLL_ONTO_WHEELS_FORCE`.

  The CVectors (`PACKER_COL_PIVOT`, Android's `DOZER_COL_PIVOT`, now defined after it, `vecTURRET_CENTRE`,
  `vecBARREL_END`, `TIGER_GUN_POS`) stay where they were: cl lays a folded CVector out after the scalars, wherever
  it's defined. The object already had `PACKER_COL_PIVOT`, defined on line 2132, after `CAR_BALANCE_MULT` (6929).
- `BONNET_DRAG_MULT` is ProcessSwingingDoor's static, its only reader. The original has it among the functions' statics
  (8d31cc, between VehicleDamage's and UpdateWheelMatrix's), not in the file's section. Its alias row is the static's.
- RcbanditCheck1CarWheels' guard is `$S17` now (was `$S15`): cl numbers `$S` through the file. Its data and alias rows
  follow.
- `data-rows.py data` placed both, and `asm/data/008d31cc_unk_8d31cc.asm` is gone.

`asm/data`: 0x276d bytes in 77 files to 0x26f1 in 76 (data-coverage.py). `asm/rdata` unchanged.
