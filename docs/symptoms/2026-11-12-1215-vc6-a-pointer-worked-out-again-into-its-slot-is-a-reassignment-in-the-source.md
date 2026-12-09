# VC6: a pointer the original works out again into its own slot is a reassignment in the source

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: registers

**Symptom:** a RenderWare function whose header pointer (`resEntryHeader = (RxD3D9ResEntryHeader *)(resEntry + 1)`)
the original computes again from `resEntry` part way through, `mov eax, [resEntry]; lea ebx, [eax + 18h]; mov
[esp + 2ch], ebx`, and whose slot for it holds another local in between (a copy loop's count). Ours keeps the pointer
in a register the whole way, and every register and slot after it differs (`_rxD3D9SkinInstance`, 7c8d60, 152
instructions off).

**Try:** the reassignment written in the source where the original reloads it (`resEntryHeader = (RxD3D9ResEntryHeader
*)(resEntry + 1);`), even though the value hasn't changed: VC6 then treats the pointer as dead before it, gives its slot
to the other local, and frees its register. In 7c8d60 two of them, after the vertex stream loop and before the
triangle-list test inside the mesh loop, took it to 2 instructions and 4 bytes of frame.

The opposite case: an address the original works out once early (`lea ebp, [ebx + 8]` for `&resEntryHeader->indexBuffer`)
and keeps in a slot of its own through a loop for a use after it means that use reads through a pointer *not* reassigned
in between. With `resEntryHeader` reassigned, `resEntryHeader->indexBuffer` at the Unlock reads through the new value;
only a copy of the header taken before the reassignments (or a pointer to the field) gave the original's slot, so that
form is a FAKEMATCH (#1973) until a natural one turns up.

Also seen there: a `RwUInt16` count (the mesh header's `numMeshes`) copied into a local and counted down tests as a word,
`mov ax, [esi + 4]; cmp ax, di; je` and then `and eax, 0ffffh` before a `dec eax` loop; a `RwUInt32` local gives
`xor eax, eax; mov ax, ...; cmp eax, edi`.
