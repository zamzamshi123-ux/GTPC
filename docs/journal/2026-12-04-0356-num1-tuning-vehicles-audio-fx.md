# 2026-12-04: (num1) the vehicles', audio's and effects' tuning literals explained (#4452)

Part of the leftover pass on #4452. About 7,800 of the inventory's literals are tuning floats, and the user's rule for
those is a short comment saying why they stay bare.

## Done

Each of these files gets one comment, before its first function, saying its bare float literals are tuning and
arithmetic with no name, and how many of their values Android's file of the same name also has as literals:
Vehicles' Automobile, Vehicle, Bike, boat, Heli, Planes, train, Floater and WaterLevel; Audio's AEVehicleAudioEntity,
AEWeaponAudioEntity, AEWeatherAudioEntity, AECollisionAudioEntity and AEScriptAudioEntity; Effects' fx and fxEmitter.
Comments only.

## Learned

- The counts come from a scan of each file's float literals (tools/bare-literals.py's float, timer and screen
  categories) against the float values in Android's file: 98-100% for these files (Automobile.cpp 458 of 460,
  Vehicle.cpp 422 of 422, AEVehicleAudioEntity.cpp 421 of 421). Android names none of them.

## Next

- The same comment for the other tuning-heavy files (Core, Control, Peds, Tasks, Weapons, Renderer), in their own PR.
