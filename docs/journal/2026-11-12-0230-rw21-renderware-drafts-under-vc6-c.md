# 2026-11-12: RenderWare drafts under VC6, third batch (rw21)

**Done**
- baworobj.c: `RwCameraForAllClumpsInFrustum` (7516c0) from 254 bytes off to 193: the camera's extension read after the
  frame count's increment (as rw18 found for `RwCameraForAllAtomicsInFrustum`) gives the original's first loads, and
  the sector loop as `i > 0` gives its one shared return.
- babinwor.c: what VC6 does with `PlaneSectorStreamRead` (763310) written with each left arm's own test, in the drafts'
  note; unchanged.

**Left**
- `RwCameraForAllClumpsInFrustum`: the loop guard is a jle where the original has je (`i` itself gives the empty
  frustum an epilogue of its own), and the original computes the list's end before its first link.
- `PlaneSectorStreamRead`: VC6 merges the two left arms' store and test, which the original keeps apart.
