# 2026-11-19: dec1, the maintainer's ruling 5 on #3296: the class A close requests

**Done:** comments only. The `FAKEMATCH` tags of #563, #614, #877, #973, #1032 and #1772 become plain notes. Each note
says what the form is and what shows it's the original's, from zsrv's fmtri triage (class A, 2026-11-14) and the
issues' later notes. #821 was already untagged and closed by fm8's #3462.

- **#563** (d3d9vertexdeclaration.c's per-case `dst = mem;` copies). Under VC6 9044, the SDK object's compiler,
  stepping `mem` itself or `mem + i * stride` is measured wrong (300 and 44 instructions off).
- **#614** (`CCarFXRenderer::InitialiseDirtTexture`'s alpha self-assignment). Only a store of the byte's own value
  leaves the original's dead pointer (fmE2), and libGTASA's rows have room for the statement at line 261 (solo9).
- **#877** (`CBoat::PreRender`'s test for 8 and constant stores). cl 13 doesn't peel the loop, and clang's unrolled
  copy can't say otherwise.
- **#973** (TimeCycle.h's Green before Red). With libGTASA's flat sum, the commute log's ranks give the original's
  call order only with this declaration order.
- **#1032** (`_rwD3D9LightsEnable`'s if around a do-while). A for, a while and an if around a for are all measured
  wrong under VC6 9044.
- **#1772** (`_rwCPUHave3DNow`'s signed and). Every unsigned form gives a `shr` under VC6 9044.

The bageomet.c site under #563 (`RpGeometryStreamRead`'s stream copy) isn't covered by the triage, and libGTASA's
DWARF contradicts it (rwdw). So it moves to a new cleanup issue, #3467, and keeps its tag.
