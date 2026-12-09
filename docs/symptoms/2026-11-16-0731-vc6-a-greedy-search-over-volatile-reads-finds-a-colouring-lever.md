# VC6: a greedy search over volatile reads finds which reference decides a colouring

Family: locals

**Symptom:** a RenderWare draft whose SDK object has the exe's bytes is off in its colouring and frame from early on,
the notes give a requirement ("geometry's first piece must end before the if", "numStreams must get ebx"), and no
written form found reaches it. In D3D9AtomicDefaultInstanceCallback (7578c0) one volatile read of geometry for
`_rpD3D9AddDynamicGeometry` met rwcol2's requirement (328 -> 257 diff lines). Then, trying a volatile read of every
other occurrence of every local, one at a time, `lockedSinceLastInst` read volatile in the lock loop's unmanaged
arm dropped it to 27. That pointed at the statement itself: the SDK object stores the value back to
lockedSinceLastInst's own slot, so the source was `lockedSinceLastInst |= vertexStream->geometryFlags;` (as in
_rpD3D9SkinGeometryReinstance), not `usageFlags = lockedSinceLastInst | ...`. Written that way, with no volatile
there, it was 6 lines off, and two small forms gave the exact bytes.

**Try:** scratchpad tool `vs.py` (asm22): it compiles up to 24 renamed copies of the function in one VC6 run, each
with one more occurrence of a local rewritten as `(*(T volatile *)&x)`. It scores each copy against the exe with
relocations masked and keeps the best each round. Read a big drop as where the source is wrong, not as the fix.
Look at what the volatile read changes in the asm, and write the statement the SDK object's stores and slots show.
On 7c9680, 7c90d0, 754e20, 759790 and 75e5e0 the search levelled off far from the SDK object (250 to 340 lines) or
found nothing, so it doesn't replace reading the log.
