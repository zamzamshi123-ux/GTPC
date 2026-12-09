# 2026-11-30: (mobj) magic numbers: collision (#4525, part of #4452)

## Done

All new names are marked `// real name unknown`:
- `Collision/ColPoint.h`: `MAX_COLLISION_POINTS` (32), the size of the CColPoint arrays ProcessColModels fills; its
  six `nNoOfCollisions < 31` are `MAX_COLLISION_POINTS - 1` (#4498 asked for this name).
- `Collision/Collision.h`: ProcessColModels' static list sizes `MAX_COLMODEL_TEST_SPHERES/LINES/BOXES/TRIANGLES`
  (128, 16, 64, 600, with the triangle lists' `599` caps as `- 1`), `MAX_MADE_INVISIBLE_ENTITIES` (10),
  `COL_MODEL_CACHE_SIZE` (50), and the camera cache's `COL_CACHE_TRI_BACK` (0xffff) and `COL_CACHE_TRI_FRONT_END`
  (0x7fff).
- `Collision/ColTriangle.h`: the lighting byte's `COL_LIGHTING_DAY_MASK`, `COL_LIGHTING_NIGHT_SHIFT`,
  `COL_LIGHTING_MAX_LEVEL` (CalculateLighting), `COL_LIGHTING_FULL` (0xff, the nine volumes Collision.cpp makes in
  code) and `COL_LIGHTING_DEFAULT` (0x48, CObject::Init's).
- `Collision/CompressedFloat.h`: `COMPRESSED_TRANSLATION_SCALE` (128), `COMPRESSED_NORMAL_SCALE` (4096),
  `COMPRESSED_TRANSLATION8_SCALE` (8), also for ColTriangle.h's plane offset and Collision.cpp's DECOMPRESS_COL_COORD.
- `Collision/ColModel.h`: the record tags `COL_FILE_TAG_COLL/COL2/COL3`, used by CollisionPlugin.cpp, which also names
  its header's `COL_TAG_NAME_SIZE` (24).
- `Collision/ColStore.h`: the quad tree's `COLSTORE_WORLD_HALF_SIZE` and `COLSTORE_QUADTREE_DEPTH`, the slot boxes'
  `COLDEF_BOX_GROWTH` (120), `COLDEF_OTHER_AREA_INSET` (-80) and `COLDEF_LOAD_INSET` (-110), and LoadCollision's
  `COLSTORE_VEHICLE_LOOKAHEAD` (20).
- `Collision/ColAccel.h`: `IPL_LOD_CHILD_DRAW_DISTANCE` (400) and `IPL_LOD_MIN_DRAW_DISTANCE` (300).
- Existing names: the disk test's `17` and `60` are `COLPOINT_PIECETYPE_FRONTBIKEWHEEL` and `SURFACE_TYPE_WHEELBASE`;
  the camera's sector clamps' `119` are World.h's `NUM_SECTORS_X/Y - 1`.

About 86 literals.

## Decided

- Android has all of these as literals (its CollisionFloat is a float, so it has no 128 at all), and libGTASA's DWARF
  names none.
- Left: TestLineBox_DW's sign-bit packing, ProcessColModels' `m_nPieceType <= 2` (its meaning isn't stated), the
  epsilons, the unused CLoopTimer, and IsThisVehicleSittingOnMe's two `4` loops (the car's and the bike's ground
  arrays, which their owners size). LoadCollision's mission-entity `75` is script.h's.
- Outside this subsystem, for their owners: the `CColPoint ...[32]` arrays (World, Physical, Peds, Task, script5,
  Population, Bike), Automobile.cpp's and Bike.cpp's `nNoOfCollisions < 31`, World.cpp's `< 32`, Vehicle.cpp's
  `SetCollisionLighting(0x48)`, and FileLoader's `"COLL"` tags.
