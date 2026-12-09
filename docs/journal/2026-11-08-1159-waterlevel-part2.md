# 2026-11-08: WaterLevel.cpp, part 2 (#287)

**Done:** 15 more of `Game/Vehicles/WaterLevel.cpp` match: `WaterLevelInitialise`, `PreRenderWater`, `SetCameraRange`,
`FindNearestWaterAndItsFlow`, `RenderWaterFog`, `CreateBeachToy`, `RenderWaterTriangle`, the flat renderers
(`RenderFlatWaterTriangle`/`Rectangle` and their `_OneLayer`s, `6ee080`, `6ebec0`, `6e8ed0`, `6e9940`),
`RenderHighDetailWaterTriangle` and its `_OneLayer` (`6eddc0`, `6e8780`), and the out-of-line copies of
`FindWaveMultiplierFromDistToCam` (`6e6ea0`) and `CRenPar::Interpolate` (`6e5280`, filed under #286). Six more are drafts:
`RenderWaterRectangle`, `RenderHighDetailWaterRectangle` and its `_OneLayer`, both triangle splitters and
`RenderWakeSegment`.

**Learned:** PC renders two layers in the flat and detailed renderers (Android one), and its second layer's alpha (90), the
highlight's 255 and 0.1, and a per-vertex skip flag (`unk_c278e0`) are variables. `WaterLevelInitialise` retries opening
`water.dat` and keeps each texture's raster (the label `gpSeaBedTex` sat on the sea bed's raster: renamed `unk_c228b0`).
`RenderAndEmptyRenderBuffer` is inline (`RenderWakeSegment` and `RenderBoatWakes` have it in place). Three symptom files of
the same date: the index list in two threes, `RwRGBA` for colour globals with static data, and the split body the original
has in place with its Interpolates out of line.

**Decided:** `AddWaterLevelTriangle`/`Quad`'s `CWaterManager__` labels renamed to their Itanium names, as the name check
failed on `WaterLevelInitialise`'s calls. Six model indices the beach toys use are declared under the binary's names
(`miLotion`...), as `ModelIndices.h` does.

**Next:** `RenderWater` (`6ef650`) and `RenderBoatWakes` (`6ed9a0`) are untouched: the second needs `CVector2D`'s
`operator/` and PC's own constants (`* 0.04f` for Android's `* 0.01f * 4.0f`, the raster global). The drafts' comments say
what differs; `RenderWaterRectangle` is 5 bytes from matching once the split's local is right.
