# 2026-11-07: CModelInfo's lookups from source (#2)

**Done:** 17 functions of `Game/ModelInfo/ModelInfo.cpp`, 4c5940 to 4c5c80: the `GetModelInfo` family, `Get2dEffectStore`, the eleven
`Is*Model`s and `IsVehicleModelType`. All of them came out of Android's source as it is.

**Decided:** only the part that needs no store of a class that's still incomplete. The global for the 2d effects is `d2fxModels`,
this binary's label, where Android has `ms_2dEffectStore`.

**Next:** `Initialise`, `ShutDown` and the `Add*Model`s need the other stores, so `CPedModelInfo`, `CVehicleModelInfo` and
`CWeaponModelInfo` at their full size first.
