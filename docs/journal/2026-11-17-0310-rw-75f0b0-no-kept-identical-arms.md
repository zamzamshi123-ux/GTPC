# 2026-11-17: _rpD3D9GenerateVertexShader and #2993's identical-arms `?:` (r75f)

**Done:** notes only. `_rpD3D9GenerateVertexShader` (75f0b0) is still a draft at 63 masked (cut copy 33), its two
tagged volatile reads of desc unchanged.

**Learned:**
- #2993's lever (VC6 doesn't forward the merged value of an identical-arms `?:`) needs the `?:` to SURVIVE to the
  colour pass, and on desc it never does here. With the reads taken out (cut copy 59 masked), every `?:` on desc
  compiles to the same code as no reads, and desc's piece from the prelit test to the switch keeps prio 1, weight -2:
  `desc = c ? desc : desc` with c = desc, useNormals, useTangents, effect, pText, numWeights, fogMode;
  `desc ? &desc[0] : &desc[0]` into desc or into a pointer local read by the prelit test and both arms;
  `(const RwUInt8 *)desc + 1` arms into a byte pointer for the arms' tests; `?:` inside the tangent test and the
  switch expression.
- VC6 forwards copies through MERGES too: a pointer local set from desc at the prelit test and again after each of the
  three prints (so it is never live across a call) is forwarded into every read, also through `(RwUInt32)` casts and
  `^ 0`. Identical if/else arms on desc and `useTangents && desc` / `else if (useTangents)` fold before colouring.
- A `?:` whose arms differ at IL time (`useTangents ? desc : (const ... *)(RwUInt32)desc`) is kept, but as code.
- In #2993 the `?:` sat right before `if (uvAnim != NULL)`, a test of the same value, which likely takes the `?:`'s own test.
  This stretch has no test of desc, so a kept `?:` on desc would have to add a test the exe doesn't have.

**Next:** the requirement is unchanged (two code-free references to desc in the stretch's call-free blocks, weight
-2 to >= 1). The forms left to try are ones whose references disappear AFTER colouring (a copy coloured onto its own
source, cross-jumped tails), and none of the forms tried here survives that long. Kit: ~/.cache/gtasa-pc/helpers/r75f/
(rs.sh rewrites the stretch from a file in s/, run.sh applies edit pairs; both log and score the cut copy).
