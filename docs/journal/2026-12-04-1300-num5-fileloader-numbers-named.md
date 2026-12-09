# 2026-12-04: (num5) FileLoader_overlay.cpp's numbers named (#4452)

The rest of FileLoader_overlay.cpp after num1's #4971 (the data files' flags): CObjectData's built-in entries,
CStreaming::Init's sizes and defaults, the roadsign text table and carcols.dat's colour sets.

## Done

- `ObjectData.h`, invented: `OBJECT_INFO_DEFAULT`, `_NO_CAMERA_COLLISION`, `_FENCE`, `_FENCE_NO_CAMERA_COLLISION`,
  `_GRENADE` (the five entries CObjectData::Initialise sets up) and `NUM_BUILTIN_OBJECT_INFOS` (object.dat's first).
  Initialise's subscripts and SetDynamicIndex calls use them, as do Object.cpp, ObjectData.cpp and
  ProjectileInfo.cpp (the grenade's). The default's mass is the existing `OBJECT_INFINITE_MASS`.
- `Streaming.h`, invented: `NUM_STREAMING_IMAGES` (ms_imageOffsets/ms_imageSizes), `EXTRA_OBJECTS_DIR_SIZE`,
  `STREAMING_DEFAULT_MEMORY`, `STREAMING_DEFAULT_VEHICLES_LOADED`, `NUM_RW_OBJECT_INSTANCES`.
- Existing names: BaseModelInfo.h's `MI_ALPHA_OPAQUE`; ModelInfo.h's `MODELID_CAR_DOOR`..`MODELID_BODYPART_2` for
  the always-loaded models 374-381; `NUM_STREAMING_CHANNEL_MODELS`, `MAX_PEDS_LOADED`, `NUM_STREAMING_FILES`; 2DEffect.h's `ROADSIGN_TEXT_SIZE` and
  `ENTRYEXIT_TITLE_LENGTH`; VehicleModelInfo.h's `MAX_POSSIBLE_VEHICLE_COLOURS` and `NUM_VEHICLE_COLOUR_SLOTS`.
- `2DEffect.h`, invented: `ROADSIGN_LINE_LENGTH` (one of the sign's four 16-character lines).
- `MAX_LOADED_BUILDINGS` (gpLoadedBuildings), invented, in the file next to its array.
- sizeof() for the CD directory entry's name and its entry count, and carcols.dat's line buffer.

## Decided

- Comments in place of names: the collision file buffer, sscanf's 33-character roadsign buffers, the default's
  half-submerged buoyancy, the four list ends after RESOURCE_ID_LISTS, a model name's 20 characters, the image's
  version tag and the 2 x 2 car colour texture.
- `#define`s, existing names and sizeof only, no new includes. Same bytes.

`tools/bare-literals.py`: FileLoader_overlay.cpp 296 → 251, streaming.cpp 90 → 86.
