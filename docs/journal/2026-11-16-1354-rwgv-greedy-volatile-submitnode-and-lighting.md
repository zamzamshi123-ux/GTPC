# 2026-11-16: greedy VC6 volatile search on rxD3D9SubmitNode and the lighting callback (rwgv)

**Done**
- Ran the greedy VC6 volatile-read search (w16b's gv.py: one volatile read at a time, scored raw and masked against the
  SDK object) on `rxD3D9SubmitNode` (80e270, 226 / 448) and `_rxD3D9VertexShaderDefaultLightingCallBack` (761170,
  197 / 85). Neither matches. Each draft got a `(rwgv)` note with the measurements. No code changed.

**Learned**
- 80e270: the only big drop is in the four do-while copy loops. A volatile `src++` in any of them keeps src in memory, and
  the entry then comes out as the SDK object's (111 to 131 raw from 226). Writing any one loop as a `for` over
  `vertices[i]` gives 99 to 107 (64 to 72 masked), but every `for` adds a `test; jbe` guard the SDK object doesn't have, and
  an indexed do-while counts up where the SDK counts down. So the loops are do-while loops with a walking pointer, as the
  draft has them. What differs is src's web: the SDK object loads the src copy from vertices' slot inside each arm, and
  vertices never gets a register, not even in the small path's loops. The SDK's own `RwIm3DVertexGetNext(src)`, `++src`,
  src set inside each arm and src set once at the top all give the same object as the draft.
- 761170: over all 287 occurrences, nothing stands out. The best is curLight in memory (172 / 66, as rw17 found), then the
  directional loop's `cur != end` (179 / 74). No single statement is located as written differently, so r76's per-arm
  flag priority requirement stands.
- Compiling a cut-down copy of a big RW file (its prelude plus the one function) gives the same bytes for that function
  and takes about 1 s per variant instead of 10 s.

**Next**
- 80e270: a colour-log comparison of the base draft and the one-`for` variant (fddd: the large path's textured loop
  indexed), to see which src or vertices piece changes and what natural do-while form would give the same change.
