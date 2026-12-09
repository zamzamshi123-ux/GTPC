# 2026-11-13: rw6, bacamera.c: CameraSync matches, by the same node count as the rotation

Task: the RenderWare drafts whose x87 code is right and whose integer instructions aren't. Claimed on #359 (7ee5a0).

**Done**
- `CameraSync` (7ee5a0, 416 bytes) matches and is accepted: FAKEMATCH #2291. In `CameraBuildPerspViewMatrix`, which it
  inlines, RwV3dScale and RwV3dIncrementScaled are two macros of the function's own with a named temporary for each
  product, the scale statements lose the outer brackets, at.x is copied unbracketed (three integer copies, as the
  original has), and pos.z's dot product is written out with a bracket round pos.x and one round at.y.
- The count was measured first: with dummy statements at the top, one to twelve nodes, only eight more than the SDK
  header's macros give puts at's copies, RwMatrixOptimize's pushes and the three `fstp st(0)` where the original has
  them (docs/symptoms/2026-11-13-1532-vc6-schedules-in-regions-of-81-nodes-*, from #2289).
- 160 forms match out of 8192 (four mixes of macro bodies and bracketed statements, each with the same 40 of 2048
  bracketings of pos.z's products), so neither the macros nor pos.z's brackets are shown by the asm: the count and
  the operand order are.

**Learned**
- The same kind of macro (named temporaries for the products) reaches the count here and, with other brackets, in
  `RwMatrixRotateOneMinusCosineSine` (#2287, matched in #2289 with pointer temporaries instead). One text for the
  vector macros that fits both with nothing else bent would be evidence for the SDK's own; not found.
- A draft that inlines a static function can still go in a one-compile search: each variant is the static function
  under its own name followed by the caller, and the other callees declared extern.

**Decided**
- Accepted with tags, as #2289: the instructions were all there and the issue says what would settle the form.

**Next**
- The same count on `CameraBuildParallelViewMatrix` (7ef1f0: RwMatrixOptimize's `push 0` ahead of pos.z's dot
  product is this), then `_rpD3D9SkinVertexShaderAtomicRender` and step 2 of the task, none of which this pass
  reached.
