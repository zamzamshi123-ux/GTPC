# 2026-11-17: _rpD3D9GenerateVertexShader (75f0b0): the spot loop's read gone and the exe's frame

**Done:** on top of #2967, `_rpD3D9GenerateVertexShader` (`src/RenderWare/driver/d3d9/d3d9vertexshader.c`) loses
the volatile read in the spot loop and gets the exe's frame. try-func's scorer goes from 68 masked / 143 raw to
63 / 66; the cut copy goes from 38 / 124 to 33 / 47. Still a draft.

**Found:**
- Spot loop: `offset = offsetSpotLights + 1 + i * 4;` at the top of the body, then `offset`, `offset + 1` and
  `offset + 2` (tagged FAKEMATCH #2898). VC6 makes no "+ 2" temp, so numLightsGroup keeps ebx and the loop is the
  exe's instruction for instruction. With a local for "+ 0" or "+ 3", or a running offset, it is the same as before
  or worse.
- Frame: numLightsType, base and numLightsGroup declared in each light type's block (raw 118 -> 49), and useNormals
  and useTangents declared ahead of normalReg (the exe's zero-store order, 49 -> 47). Read through VC6's packer
  (symptom 2026-11-17-0040).
- desc's two reads stay: no code-free reference survives to the weights (copies of desc are propagated; dead reads,
  empty ifs, `desc = desc`, `x && x`, `?:` all fold), and no statement in the stretch can read through desc
  instead of a copy without adding code (the useNormals and useTangents tests read frame slots, the switch reads
  effect's register).

**Next:** desc's piece from the prelit test to the texcoord switch (weight -2, needs 1). What's left is the two
reads and the tangent print's RwEngineInstance register.

**Tools:** helpers/r75e/ (r75d's kit, plus slots3.py: exe and ours esp slots with CFG-tracked depth, refs.py:
memory references per frame slot on both sides).
