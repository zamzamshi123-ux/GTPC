# VC6: a value worked out once ahead of a loop with calls or stores in it is a local, not the member

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** a RenderWare draft under VC6 reads a struct's member inside a loop on every pass, where the original works
the value out once ahead of the loop. Two shapes in skind3d9.c:
- `instancedData->baseIndex = instancedData->minVert + (resEntryHeader->vertexStream[0].offset / stride);` has the
  `div` inside the loop with the offset loaded again each time; the original has one `div` ahead of the loop, on the
  register that still holds `baseIndex * stride` from the store before it (`_rwSkinD3D9AtomicAllInOneNode`, 7c7b90);
- `dispatch.offsetBoneMatrices + ... * 3` as an argument reloads the byte and widens it (`and eax, 0FFh`) on every pass;
  the original widens it once ahead of each loop and keeps it in a stack slot
  (`_rpD3D9SkinVertexShaderAtomicRender`, 7c8060).

**Try:** VC6 can't move the read out, as the loop's store or call may change the member, so the original read something
it knew didn't change: a local. For the first, `offset = baseIndex * stride;` stored to the member and divided in the
loop; for the second the byte local the member had just been copied to (`lastOffsetBoneMatrices`), in all three
uploads. 7c7b90 matched with the first (and the pointer local of
docs/symptoms/2026-11-13-1219-vc6-an-offset-added-once-*); the second took 7c8060's loops to the original's code.
