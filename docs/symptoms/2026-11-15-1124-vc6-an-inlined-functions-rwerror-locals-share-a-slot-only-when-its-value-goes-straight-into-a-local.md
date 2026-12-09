# VC6: an inlined function's RwError locals share a slot only when its value goes straight into a local

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** a RenderWare function under VC6 with a frame bigger than the SDK object's, where the extra slots are the
`RwError` locals of the RWERROR blocks of a `static` helper VC6 inlined (each one in a slot of its own, `push <code>;
mov [esp+N], 1` at a different N in each block), while the SDK object puts every RwError of the function in one slot.
The caller's own RWERROR blocks share one slot, and at most one of the helper's shares it.

**Try:** give the helper's result to a local in a statement of its own, or in an assignment inside the test:
`pipeline = PipelineUnlockTopSort(pipeline); if (pipeline == NULL) return NULL;` or `if ((r = h(x)) == 0)`. When
the inlined call's value is tested directly (`if (!h(x))`), returned (`return h(x);`), passed as an argument, used in
arithmetic (`r = h(x) + 1;`) or stored to a global, VC6 makes all the helper's address-taken locals conflict with each
other (each RwError, and also a struct whose address is passed, like PipelineUnlockTopSort's `data`). A helper that
returns nothing, or whose value the caller ignores, keeps them apart like the caller's own blocks. Neither the inline
marking (`static`, `__inline`, `__forceinline`) nor where the helper's other calls sit changes it. RxLockedPipeUnlock
(805f40) went from a 0x20 frame and 211 instructions off to the SDK object's 0x14 frame with this (and the two
statement-order fixes in its comment), and matches. VC6's frame list, packing and slot sort themselves are cl 13's
(docs/decompiling.md#the-stack-frame): read from C2.DLL 9044 (the list insert at 10713312, the packing at 1074764f,
the 112-byte repacking and the over-128 sort by references per 1000 bytes at 1076fc94) and checked on tiny cases.
