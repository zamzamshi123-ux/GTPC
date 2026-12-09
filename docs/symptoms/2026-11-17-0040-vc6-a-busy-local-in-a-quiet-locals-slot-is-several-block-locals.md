# VC6: a busy local sharing a quiet local's frame slot was several block-scope locals

Family: locals

**Symptom:** a draft has the original's instructions with registers and esp slots masked, the same number of frame
slots, but different pairs of locals share them. In `_rpD3D9GenerateVertexShader` (75f0b0) the exe pairs base (12
memory references) with useTangents (4) and numLightsType (9) with normalizeNormals (4), in slots above fogMode;
ours pairs base with useNormals and numLightsType with numWeights, low in the frame. Moving or rescoping declarations
at function scope changes nothing.

**Why:** VC6's packer (ida/vc6frame2's notes) lists the locals by memory references, highest first, and puts each in
the newest slot that holds nothing it conflicts with, making a new slot when none fits. A local with 12 references
is placed early and can't end up in a slot opened by a local with 4. It can if it is really three locals with 4
each: the three light types' loops each had their own numLightsType, base and numLightsGroup, declared in that
type's block. With them in the blocks, the 75f0b0 cut copy goes from 118 to 49 lines off with no masked change.

**Also (the spot loop's bound, symptom 2026-11-17-0010):** when a common-subexpression temp takes the register the
original gives a loop bound, try writing the offsets through a local set at the top of the body
(`offset = base + 1 + i * 4;` then `offset`, `offset + 1`, `offset + 2`). VC6 then makes no temp of its own, and
the bound keeps its register with no extra reference.

**Try:** count each frame slot's memory references in the exe (esp depth tracked through the CFG) and list which of
your locals land in it. When a slot pairs a busy local with a quiet one created later, split the busy one into the
per-block variables its uses fall into. The prologue's zero stores follow declaration order, so they order the
initialised locals' declarations.
