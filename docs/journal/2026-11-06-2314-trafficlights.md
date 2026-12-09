# 2026-11-06: CTrafficLights from source

**Done:** 12 functions match (#74, and the end of #73, whose last functions are `CTrafficLights`' rather than `CTagManager`'s):
`DoesLineSegmentIntersect`, `LightForCars1`, `LightForCars2`, their `_Visual` forms, `LightForPeds`, `ShouldCarStopForBridge`,
`FindTrafficLightTypeFromOrientation`, `FindOrientationForTrafficLightType`, `FindTrafficLightType`, `IsMITrafficLight` and
`ShouldCarStopForLight`. One FAKEMATCH, #534.

**Learned:** the asm's labels were wrong here: 49d520 was called `FindTrafficLightType`, and it's
`FindOrientationForTrafficLightType`, while 49d2d0 to 49d3a0 were `TrafficLightCheat` and `TimeToSwitchTrafficLightTo*`, and
they're `LightForCars1`, `LightForCars2` and their `_Visual` forms. They're Android's names in asm/ now, as are the model
indices (`_miMtraffic2` and so on), since the name check refuses the old ones. `config/functions.csv` still has the old names.
This build's traffic lights cheat is 30, not Android's 37.

**Decided:** `DisplayActualLight` stays in asm for now, as it needs most of the renderer's declarations.
`sub_49E5E0`, `sub_49E5F0` and `sub_49E600` are small inlines with no class that this file shows.

**Next:** `DisplayActualLight`.
