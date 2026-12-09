# 2026-11-30: (mren) magic numbers: the pipes, plants and grass (#4542, part of #4452)

## Done

- `PC_PlantsMgr.h`: the triangle skip mask (`& 7`), the plant slots, the models and textures of a set, the location
  triangles (256), the collision entity entries (40), the plant types a triangle has (3), Update's collision entity
  and triangle ranges (340, 100, and their squares) and plants.dat's field count (18). The sector maths uses World.h's
  `SECTOR_FROM_COORD` and `NUM_SECTORS_X/Y - 1`.
- `PC_GrassRenderer.h`: CPPTriPlantBuffer's model sets (4), and CGrassRenderer's alpha distances (the start 10, the
  3 / 60 CPlantMgr sets, and the 20 the plants fade over).
- `MBR/CustomPipelinesCommon.h`: `ENVMAP_SHININESS_SCALE` (254.0f) for the three env map passes. A #define, so it stays
  the exe's one shared literal, as the comments that dropped the old const SHININESS_SCALE want.

18 new defines, all invented and marked `// real name unknown`: Android's headers have only the three already here.

## Left

- CustomBuildingRenderer.cpp's day/night minutes (360, 420, 1200, 1260): #4582 names them in Coronas.h
  (`DAYNIGHT_*`); switch once it merges.
- plants.dat's field numbers (each case assigns a named member), `nPlant > 2` and the surface properties' `[3]`
  (PlantSurfPropMgr.h, VU/: mint's).
- The pipelines' vertex declarations, env matrices, the specular light's range and power, the car's 24.0f shininess,
  the texture factor's packing, CarFXRenderer's 4-byte pixels and the shade caps shift.

## Follow-up in the same PR

- PostEffects.cpp's grain test `TheCamera.GetPosition().z <= 900.0f` is weather.h's `WEATHER_NO_RAIN_HEIGHT` (#4568,
  now on main).
- Not switched, as each needs a new #include in a unit that has none of the header: CustomBuildingRenderer.cpp's
  day/night minutes (Coronas.h's `DAYNIGHT_*`, #4582) and CustomRoadsignMgr.cpp's `* 254.0f`
  (`ENVMAP_SHININESS_SCALE`).
