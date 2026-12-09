# 2026-11-12: babinwor.c's sector reads under VC6 (rw24)

**Done**
- `WorldSectorStreamRead` (762f30) matches and is accepted: Android's `BinaryWorldMalloc` helper and a size local per
  array (vertexSize, normalSize, preLitLumSize, texCoordSize and triangleSize, the last for PC's triangles) in place of
  the RWMEMORYBLOCK macro. VC6 then pushes each size once ahead of its null test, as the original.

**Learned**
- docs/symptoms/2026-11-12-1121-vc6-pushes-a-size-both-arms-pass-ahead-of-the-test.md

**Left**
- `PlaneSectorStreamRead` (763310), also with `BinaryWorldMalloc` now: the left arms' store and test merged into one
  tail, and the shared `RwStreamFindChunk` arguments not pushed ahead of the arms' test (eax in one arm, edx in the
  other). The arms' tests in each arm or after them, in all four combinations, give the same bytes.
