# 2026-11-13: rw6, bamatrix.c: RwMatrixRotateOneMinusCosineSine matches; VC6's scheduler regions measured

Task: the RenderWare drafts whose x87 code is right and whose integer instructions aren't. Claimed on #362 (7f1d00).

**Done**
- `RwMatrixRotateOneMinusCosineSine` (7f1d00, 720 bytes) matches and is accepted, with a macro of its own for
  RwV3dScale (two pointer temporaries) and all nine axis rows bracketed: FAKEMATCH #2287. The asm shows a count of
  scheduler nodes, four more ahead of right.z than the draft had, and 134 of 648 mixes of macro bodies and brackets
  give it; these are the most uniform of them.
- VC6's scheduler works as cl 13's does (docs/symptoms 2026-11-13-0353 and -0442), measured without a log: regions of
  81 nodes from the block's start, a node being an instruction or a folded temporary
  (docs/symptoms/2026-11-13-1532-vc6-schedules-in-regions-of-81-nodes-*).

**Learned**
- The count can be read off the binary by adding dummy statements at the top of the block until the integer
  instructions sit as the original's: each count gives a different arrangement, so the right one is unmistakable.
- With the SDK header's macros there is no room for more brackets, and Android's DWARF has no more locals, so the
  missing nodes are in the vector macros' own text. `CameraSync` (7ee5a0) needs eight and comes within two bytes
  with named temporaries in RwV3dScale and RwV3dIncrementScaled; a form that fits both functions and reads like a
  macro someone wrote would be evidence for the SDK's text. Not found yet: the rotation takes named temporaries only
  with `(a) * (b)` for the crossed products.
- Printing each variant's instruction stream as runs (x87 counted, integer instructions spelled out) makes a
  battery of forty variants readable at a glance, which is how the rule was found.

**Decided**
- Accepted with a tag rather than left as a draft: the instructions were all there, the count is shown by the asm, and
  the issue says what would settle the form.

**Tools** (scratchpad/rw6): `sig.py` (the instruction-stream signatures), `mass.py`, `rs*.py`/`rot*.py`/`cs*.py`/`css.py`
(the batteries), `reg1.py` (the region size).

**Next**
- `CameraSync` with the same count (eight nodes), then the other RenderWare drafts whose remaining difference is an
  integer instruction among x87 ones: `CameraBuildParallelViewMatrix` (RwMatrixOptimize's `push 0` ahead of pos.z's
  dot product), `_rpD3D9SkinVertexShaderAtomicRender`.
