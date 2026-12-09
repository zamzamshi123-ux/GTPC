# 2026-11-16: _rpD3D9GenerateVertexShader (75f0b0) prologue colouring, 290 -> 266 masked

**Done:** the draft of `_rpD3D9GenerateVertexShader` (`src/RenderWare/driver/d3d9/d3d9vertexshader.c`) reads
`desc->effect` first of its five field copies. With that the prologue has the exe's registers throughout (desc in ebx
up to the memset, dispatch in esi after it, no constant 1 in ebx). Masked (registers and esp slots, against the exe):
290 -> 266; unmasked 1195 -> 1148. A sweep of all 120 orders of the five copies found this one best; the earlier
sweep had tried only the 24 with normalizeNormals first.

**Correction:** the SDK object keeps modulateMaterial in esi in the prologue, but the exe doesn't (it keeps it in its
frame slot, as this draft does), so that part of the old note was the SDK object's, not a target.

**Left (all colouring):** desc kept in eax from the prelit test into the texture coordinate switch (its piece there has
three reloads against three uses, and ours leaves it in memory, so the two dcl_texcoord rwsprintf calls are still
cross-jumped and VC6's scratch rotor is one pick out from the prelit block on); the spot lights' first loop, where ours
gives ebx to a temporary shared by the `+ 1` and `+ 2` offsets and drops numLightsGroup, while the exe keeps
numLightsGroup in ebx and works out both offsets from the `+ 3` counter; one frame slot (useTangents) 0x18 lower.
Tried without effect: six spellings of the spot offsets (all compile the same), `switch (desc->effect)` (worse),
`>= 2` and `!= 0` forms of the switch-arm and prelit tests.

**Tools:** `build/r75b/` in the worktree: `cut.py` and `sc.sh` (a cut copy of the file, the prelude plus the one function,
compiles to the same bytes in ~6 s; prints masked and unmasked against the exe and masked against the SDK object),
`xh.py` (exe against an object, hunks, `-M` masks registers and esp slots), `sbs.py` (side by side), `permall.sh`.
