# VehicleModelInfo

Issue #96. `CVehicleModelInfo` is declared in full with PC's layout now: 0x308 bytes on `CClumpModelInfo`, with its
`CVehicleStructure` at 0x314 (no LOD atomics) and `m_remaps` as four `int16` txd slots. 85 functions match, and that takes in the
out-of-line copies of `CPool<CVehicleStructure>`, and the structure's `operator new` and `delete`. `UpgradePosnDesc`'s constructor
and destructor were in `PedModelInfo.cpp`'s chunk, and they're here, which needed `~CQuaternion` as Android has it. All of
`try-func.py --all` stayed clean with that.

PC isn't Android here in more than the layout: `FindEditableMaterialList` only resets `m_lastCol`, remap textures are marked by
`#` in their name, what's stored for `ResetEditableMaterials` is two words each, and `FindTextureCB` looks in `vehicleTxd`.

Decided: the labels `ms_numWheelUpgrades`/`ms_upgradeWheels` and `GetWheelUpgrade`/`GetNumWheelUpgrades` are the wrong way round
(the 120 bytes are the wheels, and the one-argument function returns the count), so the source uses what they do. `sub_4c9360`
keeps its placeholder, as Android has its remaps in a table instead. `sub_4C5930` stays in asm, being a bare `ret` with no
reference. The tables behind `ms_vehicleDescs` aren't defined yet, as it's only referred to.

Left: four drafts, each saying what differs (`CreateInstance`, `PreprocessHierarchy`, `GetMaximumNumberOfPassengersFromNumberOfDoors`
and `sub_4c8b60`), and `sub_4C8B00` and `sub_4C8B30`, which take arguments in registers and aren't called. They and the empty loop
in `sub_4c8b60` are the same unknown.
