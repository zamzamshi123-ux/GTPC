# VC6: split pieces start at uses, and one threaded failure edge can move them

Family: locals

**Symptom:** a VC6 (RenderWare) function with several failure paths that all reach one fallback has the right
registers almost everywhere when one failure path is left to run through the shared `if (SUCCEEDED(hr))` test, and
quite different ones when VC6 sends that path straight to the fallback. The statements are the same, and the
difference is far from the edge: dropped ranges get pieces over the function's entry block, and those pieces take
registers before the right ones can.

**What VC6 does:** after the first colouring pass, VC6 cuts each dropped range into pieces with two dataflows over the
blocks where the range is live:

- forward, a union over predecessors: a value is "in a register" at a block's end if a USE in the block leaves it
  there, or if it came in from some predecessor and the block doesn't define it. A definition does not count, so a
  range's own def starts no piece by itself.
- backward, a union over successors, but only where the value is in a register: a block keeps the value if it
  references it before any def (a block's first def counts here), or passes it on to a successor that keeps it.

A block joins a piece where both hold, and pieces join across every CFG edge where both ends hold. The weight rule
(2 per use, -2 per load or reload) then decides which pieces get a register. One edge more or less into the fallback
changes which blocks join, and so the weights of pieces that never touch that edge.

VC6 threads a failure path through a constant (`hr = E_FAIL` set anywhere before, an assignment of any constant on
the path, an inlined helper returning one, a store through a pointer) before colouring. Only a value it can't know
keeps the path joined to the test. The late blocks pass also threads jumps by known flags (`retarget flags` in the
blocks log), but only when the flags left by the jump decide the test.

**Try:** to find which edge matters, write every failure path as a `goto` to the fallback (with hr left
uninitialised, which gives the threaded colouring), then let one path at a time run through the test. The path that
gives the original's colouring shows which pieces have to change. Its code is wrong (it reads an unset hr), so it is
only a probe: read the pieces in the colour log (the block dump's `uses ... refs=` lines) and look for the source
form that gives those pieces with the threaded CFG. In `rxD3D9SubmitNode` (80e270) it is the
`IndexBuffer3D == NULL || numIndices > 65535` path: 223 -> 79 lines off the SDK object, because the zero's piece over
the render-state calls stops at the entry (weight 2, ebx) instead of running on into the unindexed path (weight 0).
