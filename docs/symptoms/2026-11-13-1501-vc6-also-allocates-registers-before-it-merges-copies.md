# VC6 also allocates registers before it merges copies

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft whose registers are swapped between two ranges, with the VC6 allocator log's block
lines showing where each range's priority comes from (2026-11-13-1204-a-register-priority-* for cl 13).

**Try:** the same lever as cl 13's applies: a statement written once at the end of an `if` and again in a new `else`
adds a block to the allocator's list (`block ranges=2 loop=1 weight=2` in `HeapFreeBlocksNewEntry`, 8099f0), and its
references count, while the bytes stay the same (the copies are merged afterwards). In 8099f0
`heap->freeBlocks = freeBlocks;` copied that way raised both heap and freeBlocks by 4, so it didn't decide the order
there, but a copy that refers to only one of two ranges moves them apart. VC6 didn't merge a copy of the final
`if (p != NULL)` test written in each arm of the size test (9 bytes longer), so check the size of each copy form.
