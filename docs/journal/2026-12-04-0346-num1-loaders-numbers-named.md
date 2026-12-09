# 2026-12-04: (num1) the data file loaders' numbers named (#4452)

The third area of the leftover pass on #4452 (inventory on the issue).

## Done

- `Core/FileLoader.h`: an IDE file's object flags (`IDE_FLAG_*`: wet road reflection, draw last, additive, door, no
  z-buffer write, no shadows, code and artist glass, garage door, damageable, tree, palm tree, flyers, wet only, tag,
  no back-face culling, no cover), which the Set*ModelInfoFlags functions and LoadObject read, and the path section's
  nodes per path and node flags (`PATH_FILE_*`).
- `Collision/ColModel.h`: `COL_FILE_NAME_LENGTH` and `COL_FILE_HEADER_SIZE`, a collision record's name and model index
  after its tag. The collision loaders' tag cases use ColModel.h's `COL_FILE_TAG_*`, which were there already.
- `FileLoader_overlay.cpp`: LoadPickup's models are ModelIds.h's `MODEL_*` (the file now includes ModelIds.h, an enum
  only; FileLoader_overlay.cpp has no count-fragile function); the path nodes' density uses pathfind.h's
  `PF_MAX_DENSITY`; the IDE's animation file names use AnimManager.h's `ANIM_BLOCK_NAME_LENGTH`.

All new names invented, marked `real name unknown`: Android has the literals. FileLoader_overlay.cpp goes from 394
counted literals to 296.

## Decided

- Left bare, with a comment: sscanf's results (each tested against its own format's field count), the letters of a
  section's or tag's name, the local name buffers, LoadOcclusionVolume's "int" test, LoadPickup's pickup type numbers
  (the IPL's own, no names known), and LoadHandlingData's column `case`s (Init_overlay.cpp; comment only, so
  5bd830's count is untouched).
- LoadVehicleObject's vehicle lists stay numbers with a comment naming carctrl.h's `CARRATING_*`: the file doesn't
  include carctrl.h, a class header, and naming them isn't worth one.

## Next

- The other areas in #4452's inventory.
