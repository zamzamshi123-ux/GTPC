# 2026-11-19: hd64, carctrl.cpp's and gamelogic.cpp's `.data` from source (#2746)

**Done:**
- **carctrl.cpp** defines Android's `CCarCtrl::MaxNumberOfCarsInUse = 12`, between `CarDensityMultiplier` and
  `bAllowEmergencyServicesToBeCreated` as the original's `.data` has it (8a5b20-8a5b2c).
- **gamelogic.cpp** defines Android's `bPenaltyForDeathApplies` and `bPenaltyForArrestApplies` (true) before
  `bLimitPlayerDistance`, and `AreaSanFran`/`AreaLasVegas` as Android's statics, with its values (the original's), before
  `SetPlayerWantedLevelForForbiddenTerritories`: the file's `.data` (8a5e48-8a5f3c). The comment that said a CVector
  array would be dynamic was wrong (cl 13 folds the constructor, as for Ped.cpp's bone positions); their alias rows are
  the statics' now.
- `data-rows.py data` placed both sections.

`asm/data`: 0x43e1 bytes in 91 files to 0x42dd in 89 (data-coverage.py, on b146d4622). `asm/rdata` unchanged.

**Next:** the `.data` runs left whose files are known but have values no source names yet: WaterLevel.cpp's (8d37d0,
with PC-only values and a 0x90-byte table at 8d3838), pickups.cpp's 0x60 bytes at 8a5f50, the 0xc4 bytes after
Coronas.cpp's section (8d4fa4), Camera.cpp's (count-fragile).
