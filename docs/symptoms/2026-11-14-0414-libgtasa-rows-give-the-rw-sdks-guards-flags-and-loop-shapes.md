# libGTASA's rows give the RW SDK's guard tests, flags and loop shapes, which move VC6's registers

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft has the SDK object's instructions but two ranges swap registers (frame in edi for ebp),
a constant 0 sits in eax where the SDK keeps it in a callee-saved register (`cmp eax, esi` after each call), or a
pointer pair swaps esi/edi, and every spelling of the same statements leaves it so. The statements are right; the
SDK's source has an extra test, flag or loop shape that adds blocks and references.

**Try:** compile our whole file with Android's r15c clang and the NDK sysroot (the RW headers in deps/ compile there)
and diff each function's row columns against libGTASA's (`helpers/rwline/fn.sh`); a run that differs is a statement
written differently, and laying out a candidate on the original's line numbers (`cand2.sh`) confirms it when every row
agrees. Matched this way: FrameSyncHierarchyRecurseNoLTM (809780: `if (!rwLinkListEmpty(&frame->objectList))` round
the object loop, the call through rwObjectHasFrameSync), HeapFreeBlocksNewEntry (8099f0: a do-while fix-up with
`while (iter++, --entriesUsed)`, `(freeBlocks != heap->freeBlocks) && ...`, a one-line
`if (freeBlocks) freeBlocks = &freeBlocks[heap->entriesUsed++];`), _rpWorldPipelineOpen (75e310: a `success` flag,
`if (success) success = create();` per create). Android's revision can be later (SkinCreate, PlaneSectorStreamRead,
RpTriStripMeshTunnel, _rwFreeListAllocReal differ in code), so check the call list first.
