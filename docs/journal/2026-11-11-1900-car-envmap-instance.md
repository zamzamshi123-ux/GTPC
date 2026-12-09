# The car env map pipeline's instance routine

## Done

- `sub_5D80D0` (5d80d0, #224) matches, in `CustomCarEnvMapPipeline.cpp` before `CustomPipeInstanceCB`.
  `functions.csv` files it under `CustomBuildingRenderer.cpp`, and zsrv's note on #224 gave it to this file. Nothing
  refers to it, like its siblings `sub_5D73A0` (CustomBuildingPipeline.cpp) and `DNInstance`.
- It's `sub_5D73A0` with a second set of texture coordinates (`rpGEOMETRYTEXTURED2`, `texCoords[1]`, `UsageIndex` 1,
  `rpGEOMETRYLOCKTEXCOORDS2`) in place of the prelit colours. It keeps that function's `FAKEMATCH (#687)` local:
  without it, 194 bytes differ.
