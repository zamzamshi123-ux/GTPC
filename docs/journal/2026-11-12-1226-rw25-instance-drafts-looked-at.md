# 2026-11-12: the D3D9 instance drafts after the skin instance matched (rw25 b)

Tried the forms that matched `_rxD3D9SkinInstance` (header reassignments, cl-13 loops as for loops) on the other
instance and vertex buffer drafts. No new match.

**Closer**
- `_rpD3D9SkinAtomicCreateVertexBuffer` (7c9680, skind3d9instance.c): the destroy loop as a for that sets the stream
  pointer at the top of each pass gives the original's loop exactly, a pointer to the streams' stride counted down from
  2 (0x721 bytes against 0x720, from 0x732). What's left is numStreams: enregistered here, in memory in the original,
  which then has edi and ecx free for the constants 4 and 12. Note at the top of its comment.

**Looked at, unchanged**
- `_rpD3D9SkinGeometryReinstance` (7c90d0): the frame's small locals sit below the declaration array in the original
  (numElements at esp+0ch) and above it here, and geometry and the header are in other registers.
- `D3D9WorldSectorDefaultInstanceCallback` (75e5e0): `sector = (const RpWorldSector *)object;` before the positions,
  before the texture coordinates or after the Lock changes nothing (VC6 sees the copy of the argument through it).
- `D3D9AtomicDefaultInstanceCallback` (7578c0): the reverse of the skin's numStreams, enregistered in the original.
- `RwD3D9SetSurfaceProperties` (7fc4d0): with every register name ignored only 54 instructions differ, and those are
  where the registers go: the original keeps surfaceProps in ecx all through (the function makes one call, at the end)
  and so needs no ebp, where VC6 here gives it esi.
