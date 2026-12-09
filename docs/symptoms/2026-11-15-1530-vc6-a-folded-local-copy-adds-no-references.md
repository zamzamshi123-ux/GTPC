# VC6: a local copy that VC6 folds adds or removes no references

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** you try #2648's lever (symptom 2026-11-15-1404) the other way round, dropping a local copy to change a
value's colouring priority, and the object comes out byte for byte the same.

**Why:** VC6 propagates a copy of a parameter, or of an address worked out from a parameter with no call or store in
between (`RpAtomic *atomic = (RpAtomic *)object;`, `vertexStream = &resEntryHeader->vertexStream[0];`,
`const RpLightTie *lightTie = rwLLLinkGetData(cur, ...);`), before it counts references for the colouring
priorities. Such a copy is never a range of its own, so writing the expression at each use changes nothing, even
inside a COM macro that names its pointer twice. In `_rxD3D9VertexShaderDefaultLightingCallBack` (761170) five such
copies dropped gave the same object; in `D3D9WorldSectorDefaultInstanceCallback` (75e5e0) the Lock's buffer through
`resEntryHeader->vertexStream[0]` did too.

**Try instead:** the lever only works on a local that is a real range: a value read from a global or from memory that a
call between the reads could change, as `DynamicVertexBufferManager[CurrentDynamicVertexBufferManager]` in 7f5b10.
Check that the local survives first (it has a register or a slot of its own in the colour log) before counting what
dropping it would change.
