# 2026-11-30: (manim) magic numbers: CVehicleModelInfo (#4583, part of #4452)

## Done

- VehicleModelInfo.cpp's frame tables (carIds .. trailerIds, ~320 ids) take their names:
  - the frames are HierarchyIds.h's `CAR_*`, `PLANE_*`, `HELI_*`, `TRUCK_*`, `QUAD_*`, `BOAT_*`, `TRAIN_*`, `BIKE_*` and
    `BMX_*`. A plane's, helicopter's and quad's first 11 frames, and a truck's first 18, are the car's (as the
    hierarchy ids' own comments say);
  - the positions are `VehiclePartPosn`'s `VEHICLE_*_POSN`;
  - the upgrade positions are `VehicleUpgradePosn`'s `VEH_UPGRADE_*`.

  The BMX's `"pedal_r"` takes `BMX_PEDAL_L`'s id and `"pedal_l"` `BMX_PEDAL_R`'s, as the original's values have it
  (commented). fakeHeliIds' and fakePlaneIds' frames stay numbers: HierarchyIds.h has no FAKE_HELI_* / FAKE_PLANE_*
  yet (the DWARF has them; HierarchyIds.h is the Renderer owner's).
- `ModelInfo/VehicleModelInfo.h`:
  - the rest of the DWARF's VehiclePartPosn as defines: `TRAIN_FRONT/MID/REAR_POS`, `PLANE_AILERON/ELEVATOR/RUDDER/
    WINGTIP_POSN`, `FAKE_PLANE_TAILLIGHT/LEFTLIGHT/RIGHTLIGHT_POSN`, `BOAT_FRONTSEAT_POSN` and `BIKE_BARGRIP/MISC_A/
    MISC_B_POSN`, with their `*_MAX_POSNS`. They're defines because more enumerators would cost every unit that
    reads the header a symbol. GetFrontSeatPosn's boat test uses `VEHICLE_TYPE_BOAT` and `BOAT_FRONTSEAT_POSN`.
  - The components' rule layout: `COMPRULE_MAX_COMPS` (3), `COMPRULE_COMP_BITS` (4), `COMPRULE_COMP_MASK` (0xf),
    `COMPRULE_NO_COMP` (15), `COMPRULE_COMPS_MASK` (0xfff), `COMPRULE_KIND_SHIFT` (12), `COMPRULE_SECOND_SHIFT` (16;
    the 28s are `COMPRULE_SECOND_SHIFT + COMPRULE_KIND_SHIFT`) and `COMPRULE_ANY_NUM_EXTRAS` (5).
  - Table sizes:
    - `NUM_VEHICLE_EXTRAS` (6), `NUM_VEHICLE_COLOURS` (128) and `NUM_VEHICLE_COLOUR_SLOTS` (4);
    - `MAX_POSSIBLE_VEHICLE_COLOURS` (8) and `NUM_VEHICLE_REMAPS` (4);
    - `NUM_WHEEL_UPGRADE_CLASSES` (4), `MAX_WHEEL_UPGRADES` (15) and `MAX_LINKED_UPGRADES` (30);
    - `VEHICLE_GAME_NAME_LENGTH` (8) and `CARPLATE_TEXT_LENGTH` (8, tabCustomPlateText's; the header doesn't see
      CustomCarPlateMgr.h, whose `CARPLATE_NUM_CHARS` (#4584) the .cpp's plate buffer and GeneratePlateText call use).
  - Colours: `VEHICLE_COLOUR_NONE` (255), `VEHICLE_COLOUR_PINK` (126), and the paint and light marker colours
    `VEHICLE_MATCOL_*` with their `VEHICLE_MATCOL_MASK`.
  - The environment map's `ENVMAP_COEFF_SCALE` (1000) and `ENVMAP_DISABLED` (0xffff).
  - Others: `VEHICLE_REMAP_SEARCH_LAST_MODEL` (630), `VEHICLE_STEER_ANGLE_NOT_SET` (999.99) and
    `VEHICLE_MAX_NUM_TIMES_USED` (120).
- VehicleModelInfo.cpp now includes ModelIds.h, for the vehicles' ids: `MODEL_LANDSTAL`, `MODEL_FIRETRUK`,
  `MODEL_JOURNEY`, `MODEL_HUNTER`, `MODEL_RCBANDIT`, `MODEL_RCTIGER`, `MODEL_COACH` and `MODEL_BUS`.

About 380 literals.

## Decided

- The frame, position and upgrade names are Android's and the DWARF's. The other new defines are ours, marked
  `// real name unknown` (Android has the literals).
- Left: gLightSurfProps' 16 (already commented), fEnvMapCoefficient's 0.25 and DOUBLE_WHEEL_POS_MULT (named statics),
  the identity frame's 60-degree turn, the material list's starting 20, the `strncmp(..., n)` lengths of their own
  strings, and m_firstColour..m_fourthColour's and m_aDirtMaterials' sizes (the struct's layout, commented by offset).
