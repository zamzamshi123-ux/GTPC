# 2026-11-17: _rpD3D9GenerateVertexShader (75f0b0), 266 -> 68 masked with three tagged reads

**Done:** on top of #2960's notes (merged into this branch), `_rpD3D9GenerateVertexShader`
(`src/RenderWare/driver/d3d9/d3d9vertexshader.c`) gets three volatile reads tagged under FAKEMATCH #2898: two of desc
(before the useTangents test and at the texcoord switch) and one through numLightsGroup in the spot lights' first
loop. try-func's masked score goes 266 -> 68 (raw 143); the cut copy 238 -> 38 against the exe and 222 -> 58 against
the SDK object. Still a draft.

**Found:**
- No natural reference for desc: code-free ones are folded, the exe has no extra instruction in the stretch, there's
  no SDK text (deps/rw36 has headers only) and Android has no D3D9 code. `switch (desc->effect)` (273) and
  `useNormals && desc->normals` on either or both flag tests (215-286) are all further off.
- Of 21 placements of one or two desc reads, the useTangents + switch pair is best. r75c's pair (useNormals +
  useTangents) is weight 2 too but pulls the default arm into the piece (250).
- The spot loop: numLightsGroup (prio 276) loses ebx to the `+ 2 + i * 4` temp (prio 384) and is dropped; one more
  reference in the inner body gives it 404, and VC6 then works out both offsets from the `+ 3` counter as the exe
  does. Symptom 2026-11-17-0010. With it numLightsGroup leaves the frame and every register matches apart from the
  reads and the picks right after them.
- The frame now has the exe's 14 slots, but other pairings (in the note); not worked further.

**Next:** the frame pairings (useNormals with the directional constant, useTangents with base, numLightsType with
normalizeNormals in the exe), then any natural form for the three reads.

**Tools:** helpers/r75d/ (r75c's kit with paths for this worktree, plus st.py for a hunk count in an address range
and specs s7-s12.py for the sweeps).
