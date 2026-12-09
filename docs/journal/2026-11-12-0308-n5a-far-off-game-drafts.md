# 2026-11-12: far-off game drafts, near-miss sweep (n5a)

**Done**
- Matched: `CPedGroupIntelligence::ComputeScriptCommandTasks` (5f7800), `CTaskComplexHitPedWithCar::ComputeEvasiveStepMoveDir`
  (653b40, FAKEMATCH #1897), `CMenuSystem::FillGridWithCarColours` (5820e0), `CAERadioTrackManager::ChooseIdentIndex`
  (4e94c0), `CWaterLevel::SplitWaterTriangleAlongXLine` (6ecf00), `CWaterLevel::RenderHighDetailWaterRectangle` (6eb810),
  and `CPhysical::ApplySpringDampeningOld` (544100, as it was, once #1913 merged its two functions.csv rows).
- WaterLevel.cpp: `RenderWaterTriangle` now comes before `RenderWaterRectangle`, and `SplitWaterRectangleAlongYLine` after
  the triangle splits, as in Android, so the two drafts above can be compiled without breaking `RenderWaterRectangle`.
- Closer: `CAEWMADecoder::FillBuffer` (5027d0) 159 -> 104 instructions.

**Learned**
- See docs/symptoms/2026-11-12-0308-*.
- Each of these drafts had one structural cause: a comparison against the stored pair instead of the copy plus the
  NULL stores' order (5f7800), the comparisons' sides (5820e0, after retrying Android's text), a retry folded into the
  outer loop (4e94c0), a parameter named differently (6ecf00), PC's poly count and split point (6eb810).
- PC's `RenderHighDetailWaterRectangle` counts triangles: `PolysNeeded = XSizeInPolys * YSizeInPolys * 2`, tested
  `PolysNeeded * 3 >= TEMPBUFFERINDEXSIZE`, and splits at `MinX + (XSizeInPolys / 2) * 2`.

**Next**
- `SplitWaterTriangleAlongYLine` (6ee5a0) may now take the same forms (the third vertex named by the equal parameter).
- `InitApplication` (7486a0) waits for `WinMain`; `someShittyCrash_afterCarBlownUp` (710310) and the d3d9raster.c
  chain (`rwD3D9RasterCopyQuad` and its callers) keep their register differences.
