# Automobile.cpp's tow, nitrous and damage functions

The second part of #273, 22 functions and four drafts: `OpenDoor`, `BurstTyre`, `Fix`, `SetTotalDamage`, `SetRandomDamage`,
`SetUpWheelColModel`, `ProcessAutoBusDoors`, `BoostJumpControl`, `DoNitroEffect`, `NitrousControl`, `BreakTowLink`,
`SetTowLink`, `PopBoot`, `CloseBoot`, `SetBumperDamage`, `SetPanelDamage`, `SetupDamageAfterLoad`,
`AddMovingCollisionSpeed`, `DoBurstAndSoftGroundRatios`, `DoSoftGroundResistance`, `RcbanditCheckHitWheels`,
`RcbanditCheck1CarWheels`.

This build differs from Android in more places than the first part did, and always in the same ways:

- Damage statuses are `if` chains here where Android has `switch`es, and the panel loops go `i <= 3`, not `i < 4`.
- `SetRandomDamage` fills its arrays in loops. `NitrousControl` asks `GetCarGunFired`, where Android has its own button.
- `DoNitroEffect` tests `MF_DOUBLE_EXHAUST` itself rather than call `GetHasDualExhausts`.
- `BoostJumpControl` tests the horn, not jump, and `m_aWheelRatios[0]` four times over.
- `sub_6a4af0` is `DoSoftGroundResistance`.

`CAutomobile__createNitroParticles` has to be gone from the build's labels before `NitrousControl` can be accepted under
Android's name for it, so accept it, rebuild, then accept its caller.

Left as drafts: `SetDoorDamage` and `DoHoverSuspensionRatios`, whose registers differ, `ProcessSwingingDoor`, 4 bytes off in
one `DotProduct`, and `GetTowBarPos`, where the shape
of the code is right and the block order isn't.

FAKEMATCH: #898, the key time in `NitrousControl`. The `x * c + c` finding is in
[symptoms](../decompiling.md#floats-floats).

Next: `VehicleDamage`, which brings the `CEventVehicleDamageCollision` functions with it, and
the big ones.
