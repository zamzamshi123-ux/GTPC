# 2026-11-19: hd64, VehicleModelInfo's frame lists from source (#2746)

**Done:**
- **VehicleModelInfo.cpp** defines Android's twelve `RwObjectNameIdAssocation` lists (`carIds` ... `trailerIds`) and
  `CVehicleModelInfo::ms_vehicleDescs`, after `gLightSurfProps`, so the file's `.data` is the original's whole
  (8a6458-8a7784, 0x132c bytes): `ms_compsToUse`, `gLightSurfProps`, the lists, `ms_vehicleDescs`, `wheelIds`,
  `fEnvMapCoefficient`. Every entry is Android's (name, id and flags, checked against the original's 12-byte rows), but
  the original has the lists in another order: car, plane, heli, truck, quad, then Android's order from boat on. As a
  file's `.data` is in definition order, they're defined in that order. `ms_vehicleDescs` keeps Android's order of
  types, which is the original's too.
- `data-rows.py rdata` then placed the frame names (`"chassis"`, `"wheel_rf_dummy"`...) as COMDAT strings, with the
  others it found ready (AnimManagerData's `sword_1`/`knife_1`, script.cpp's and cargen.cpp's `MAX_HORIZ_MOUSE_ACCEL`
  blocks), and `data-rows.py data` placed the section after a build.

`asm/data`: 0x5db1 bytes in 94 files to 0x4a85 in 93. `asm/rdata`: 0x25ba bytes in 107 files to 0x1e96 in 99
(data-coverage.py).

**Next:** Coronas.cpp's sprite names, which the original has first in its `.data`; Physical.cpp's values in Android's
order; `CCutsceneMgr::ms_useCutsceneShadows`; handlingMgr.cpp's `VehicleNames`.
