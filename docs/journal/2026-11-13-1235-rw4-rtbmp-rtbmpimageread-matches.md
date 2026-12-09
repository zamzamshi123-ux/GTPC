# 2026-11-13: rw4, rtbmp.c: RtBMPImageRead matches

Task: the drafts rw3's triage puts down to order. Claimed on #355.

**Done**
- `RtBMPImageRead` (7cdf60, 1648 bytes) matches and is accepted. No FAKEMATCH.
- Two changes, both read off the original with registers masked
  (docs/symptoms/2026-11-13-1235-vc6-an-add-in-each-arm-*): `position += size` in each palette arm, after its read; and
  the run length escape's second byte tested with an if chain, not a switch.

**Learned**
- The frame's extra 4 bytes, which the earlier notes put down to a compiler temporary, were `size` living across the
  two arms for the one add after them.
- A switch and an if chain on the same byte don't only differ in the test: the arms' ends differ, and with them where
  VC6 lays out the code after the enclosing `if`/`else`.

**Differs from Android's source**
- Android's rtbmp.cpp adds the palette's size once after the arms and has `switch (caValues[1])`. Neither compiles to
  the PC's code under VC6.

**Not matched this pass, read only**
- `D3D9WorldSectorDefaultInstanceCallback` (75e5e0): allocation. The original has the sector in ebx and the running
  offset in ebp, VC6 here the other way round (the log has ebx carrying a penalty when the sector's range is coloured,
  so it takes ebp), and it loads `sector->vertices` ahead of the tangent call's texture coordinate test where VC6
  works the test out first. Locals for the two arguments add frame.
- `_rxChaseDependencies` (80f0d0): allocation; note on #381.

**Next**
- d3d9dxttex.c's DDS reader, then bameshop.c, d3d9vertexdeclaration.c's tangent instancer and the leftovers.
