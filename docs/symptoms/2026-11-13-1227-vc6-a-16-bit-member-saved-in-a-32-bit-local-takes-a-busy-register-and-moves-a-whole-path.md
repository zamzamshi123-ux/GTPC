# VC6: a 16-bit member saved in a 32-bit local takes a busy register, and a whole path's place follows

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft under VC6 saves a 16-bit member round a call
(`const RwUInt16 locked = geometry->lockedSinceLastInst; ... callback(...); geometry->lockedSinceLastInst = locked;`).
VC6 reads the member into `di` where it's first tested, some way above, keeps the atomic in another register, and lays
the next arm (a callback whose failure returns) out in line behind this one. The original reads it into `ax` for the
test, copies it (`mov edi, eax; and edi, 0FFFFh`) over the atomic's register, loads the atomic again after the call,
and has the other arm at the end of the block, after the code both arms join, jumping back.
`_rxD3D9VertexShaderAtomicAllInOneNode` (7582f0): 112 instructions of 409 off, 61 with registers masked.

**Try:** the `and edi, 0FFFFh` is the tell: the saved copy is 32 bits wide, so declare the local `RwUInt32` (and cast
on the way back). It's then a live range of its own, not the member's read carried on, and it's coloured late enough to
take a callee-saved register that's busy. The other arm's place followed by itself: with the atomic's reload at the end
of the first arm, that arm no longer falls into the join through a reload of its own, and VC6 pulls the join up behind
it (docs/symptoms/2026-11-13-1006-vc6-pulls-*). One change took 7582f0 from 821 bytes off to 5, all frame slots.

The slots: `geomFlags` was in `self`'s dead argument slot, shared with the 4-byte descriptor declared in the rendering
block, where the original has it in the last material colour's slot. Moving that colour's declaration to the function's
top changed nothing; declaring the two descriptors with the function's locals, as the matched sector node
(`_rxD3D9VertexShaderWorldSectorAllInOneNode`) already does, gave the original's slots, and two byte locals wanted the
other declaration order. 7582f0 matched.
