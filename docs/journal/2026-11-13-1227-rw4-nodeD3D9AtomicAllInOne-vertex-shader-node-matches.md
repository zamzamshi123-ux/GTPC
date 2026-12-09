# 2026-11-13: rw4, nodeD3D9AtomicAllInOne.c: the vertex shader all-in-one node matches

Task: the drafts rw3's triage puts down to order. Claimed on #341.

**Done**
- `_rxD3D9VertexShaderAtomicAllInOneNode` (7582f0, 1248 bytes) matches and is accepted. No FAKEMATCH.
- Three changes (docs/symptoms/2026-11-13-1227-vc6-a-16-bit-member-saved-*): the morphing arm's saved lock flags in a
  32-bit local, which the original's `and edi, 0FFFFh` shows; the two descriptors declared with the function's locals,
  as the matched sector node has them; and the morphing coefficient's byte declared ahead of the fog range's.

**Learned**
- The draft's comment put it down to three things (two registers swapped, the callback's path out of line, the mesh
  header's load). All three were one local's width. A path's place can be a consequence of a reload, so a flow
  difference isn't always a flow difference in the source: mask the registers and look at what's left first.
- Where a sister function already matches, its declarations are the first thing to copy: the frame's slots follow the
  block each local is declared in.

**Left**
- `D3D9AtomicDefaultInstanceCallback` (7578c0): only looked at with registers masked (61 instructions of 806). The
  original keeps the usage flags in dl and the stream count in ebx where VC6 here reads them from the frame each time;
  not tried.

**Next**
- p2dep.c, nodeD3D9WorldSectorAllInOne.c's instance callback, d3d9dxttex.c's DDS reader, rtbmp.c.
