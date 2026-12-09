# VC6 adds to memory only when no register is free

Family: locals

**Symptom:** the original updates a field with a memory add (`add [ebp+8], eax`). Ours loads the field into a free
register, adds and stores back (`mov esi, eax; add esi, eax; mov [ebp+8], esi`, the load replaced by the stored
register's copy because the same 12 was stored there just before). Seen in `_rpD3D9SkinAtomicCreateVertexBuffer`
(7c9680), in the CPU-skinned normals' `vertexStream[stream].stride += sizeof(RwV3d)`, against its SDK object.

**Try:** find which register the load took (esi here), and keep a live value in it across the update. Here
`declarationIndex++` moved ahead of the stride and flags updates kept the incremented index in esi across them, so no
register was free and VC6 wrote the memory add, while the Offset read just before it still took esi
(`mov si, ax`). After the update, the increment is just `mov esi, 2` and leaves esi free there. That took 7c9680 from
2 masked off to a match. The memory add's register is the constant's (eax holding 12), so the constant has to be used
twice to sit in a register at all.
