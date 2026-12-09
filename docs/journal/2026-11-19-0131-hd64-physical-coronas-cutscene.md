# 2026-11-19: hd64, Physical.cpp's, Coronas.cpp's and CutsceneMgr.cpp's `.data` from source (#2746)

**Done:**
- **Physical.cpp**: its globals are in Android's order (`HIGHSPEED_ELASTICITY_MULT_COPCAR` and
  `PHYSICAL_SHIFT_SPEED_DAMP` before the `SOFTCOL_*` ones), with Android's `TEST_AI_LIGHTING_DAY_MULT`/`_ADD` after
  `TEST_ADD_AMBIENT_LIGHT_FRAC`, nothing here reading them: the file's `.data` is the original's (8cd784-8cd7c4). The
  three `TEST_BIKE_FRICTION_*` values (Android's locals) are statics of `CPhysical::ApplyFriction()`, as the original
  has them among the function statics after ApplySpeed's (8cd7ec-8cd7f8), not in the file's section.
- **Coronas.cpp**: `aCoronaSpriteNames` and `aCoronaSpriteNamesm` come first, before `LightsMult`, as the original has
  them (8d4950), where Android has them after the flare definitions; the section is 8d4950-8d4fa4.
- **CutsceneMgr.cpp** defines `CCutsceneMgr::ms_useCutsceneShadows = true` (8ac158), where Android does.
- `data-rows.py data` placed the six sections.

`asm/data`: 0x5db1 bytes in 94 files to 0x570d in 92 (data-coverage.py). `asm/rdata` unchanged.

**Left here:** the 0xc4 bytes after Coronas.cpp's section (8d4fa4-8d5068) aren't Coronas.cpp's: no definition is known
for them yet.

**Next:** handlingMgr.cpp's `HandlingFilename` and `VehicleNames` (8d3970), Android's, the same on PC.
