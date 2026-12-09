# 2026-11-16: r26a, TriStripStripTris and _rpD3D9SkinAtomicCreateVertexBuffer (drafts, notes)

**Done.** Both SDK objects have the exe's bytes, so I compared against them with registers and esp slots masked, and
with every esp offset masked (indexed declaration stores included).

- `TriStripStripTris` (759790): the pass-20 lead (the original copies `(a+b > c+d) + 1` into both arms of the last
  EDGEAVAIL term's `?:`) is the late layout pass's `copy`, not source. Here the block log shows that join at cost 21
  against the limit of 20. The one instruction over is our store of bestOffset, which the SDK's arms keep in eax, so it
  follows from the colouring (bestOffset's node has weight -12 and never gets a register). The select is now
  `currentAttempt = 3; if (preprocess) currentAttempt = 0;`, which isn't hoisted out of the pass loop: 432 -> 176
  instructions off (43 -> 38 masked). It isn't the original's form at that line (no neg/sbb).
- `_rpD3D9SkinAtomicCreateVertexBuffer` (7c9680): 0FF2h is on main. Why the CPU-skinned normals fold is in symptom
  2026-11-16-2153. What stops it (`stream = 0;` in the normals block) gives the SDK's flags and Offset forms but
  moves the frame (raw 246 -> 569), so it's notes only. The texture coordinates' FindFormatV2d argument is read at
  its push in the SDK object (no texCoord local); written so, the frame grows by 4. Not kept.

**Next:** for 759790, a form that gives bestOffset's arms a register piece (the tail copy and the zero's range should
follow). For 7c9680, a form that kills the stride's known value before the `+=` without a new framed variable.
