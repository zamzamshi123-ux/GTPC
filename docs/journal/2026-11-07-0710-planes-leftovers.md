# CPlane's constructor, VehicleDamage and BlowUpCar

`#279`. These three match, and `FindPlaneCreationCoors` is a draft, one instruction out of place: the `add esp, 8` after
`FindPlayerCoors` comes much later in the original.

The constructor's `switch` is an `if` chain on PC, with the three models that share a door first in the source and last in the
code. `BouncingPanels` is declared as `CBouncingPanel` now, as `door.h` had the class.

`VehicleDamage` is rearranged from Android's: the collision case comes first, the weapon case in the `else`, `fImpulse` is read
before the thresholds and the `bTakeLessDamage` tests are turned round.

Left: `ProcessControlInputs`, `ProcessFlyingCarStuff`, `PreRender` and `DoPlaneGenerationAndRemoval`, not tried.
