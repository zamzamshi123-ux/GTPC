# VC6: an inlined helper's parameter has a range of its own only when its argument is an expression

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: calls

**Symptom:** a RenderWare draft where the original keeps a function parameter in memory (reloading it in a loop) and
ours keeps it in a callee-saved register, and #2542's rule (a value kept across calls is an inlined helper's
parameter) seems to fit: the computations that use it look like a helper's body.

**Try:** check the argument first. VC6 gives an inlined callee's parameter a `$T` range only when the argument is an
expression (a member read such as `pq->root` in 80af60). When the argument is a plain variable and the helper doesn't
assign the parameter, VC6 uses the caller's variable directly and the code doesn't change. `RwD3D9DynamicVertexBufferLock`
(7f5b10) compiled to the same bytes with its `((x + vertexSize - 1) / vertexSize) * vertexSize` in a `static __inline`
helper (offset or index argument, at both sites or one): the colour log lists only `_vertexSize$`, no `$T`. There the
gap is another range's priority (the manager index's web), not the parameter.
