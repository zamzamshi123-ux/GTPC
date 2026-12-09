# 2026-12-04: every vehicle has a number plate of its own (GTA_FIXES, from SilentPatch, spE, #5007)

**Done.** SilentPatch's "each car has a unique number plate", "custom number plates now show up correctly in all cases"
and "custom number plates are now also allowed on bikes" (SilentPatch for GTA SA, MIT, by Silent, used with his
permission), rewritten as plain source under `GTA_FIXES`. Its "number plates are now bilinear filtered" is a look
change, so it's left out.

**Cause, in our source.**
- `CVehicleModelInfo::SetCarCustomPlate`, when a vehicle model loads, makes one random plate and puts it on the
  model's "carplate" material (`CCustomCarPlateMgr::SetupClump`), keeping that material as `pCustomPlateMaterial`.
  `CVehicle::CustomCarPlate_TextureCreate` gives a vehicle without a custom plate that material's texture: every
  vehicle of a model shows the same plate until the model is streamed out.
- `CustomCarPlatingAvailable` is `pCustomPlateMaterial != NULL`, so `COMMAND_CUSTOM_PLATE_FOR_NEXT_CAR`, the custom
  plate design command and the car generators' custom plates are ignored while the model isn't loaded, and
  `CustomCarPlate_TextureCreate` makes nothing for it either.
- `SetupClump` keeps only the last "carplate" material it finds, so a model with more than one (and an upgrade's,
  which `SetupClumpAfterVehicleUpgrade` swaps for that one material) shows the custom plate on one of them only.
- `CVehicle::SetupRender` and `ResetAfterRender` swap the plate in for `VEHICLE_TYPE_CAR` only, so bikes never show
  their own.

**The change.** Under `#if defined(GTA_FIXES)`: `SetCarCustomPlate` only clears the custom text and design (the
model's plate keeps its "carplate" texture); `CustomCarPlatingAvailable` is always true; `CustomCarPlate_TextureCreate`
makes every vehicle a plate of its own, from the custom text when there is one, otherwise from `GeneratePlateText`, and
keeps its design in `m_nCustomPlateDesign` (a byte of `CVehicle`'s padding before `pCustomPlateTexture`, so no offset
moves); and `SetupRender`, for every vehicle type, puts the vehicle's plate on all of its clump's "carplate"
materials and its design on the "carpback" ones, which `ResetAfterRender` gives their own textures back (in reverse,
with a reference held meanwhile, as `CAutomobile::CustomCarPlate_BeforeRenderingStart` does). With
`pCustomPlateMaterial` left `NULL`, `SetupClumpAfterVehicleUpgrade` does nothing, and an upgrade's plates are covered by
the render's walk. SilentPatch also gives a non-police car without a custom design a 1 in 20 chance of another
state's design; that's an addition, not a fix, so the plate keeps the map region's design, as PC's does.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
