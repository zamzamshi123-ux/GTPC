# 2026-11-16: _rpD3D9GenerateVertexShader (75f0b0), desc's piece in the declarations (notes only)

**Done:** a VC6 colour log with vc6spill's sphook on the draft of `_rpD3D9GenerateVertexShader`
(`src/RenderWare/driver/d3d9/d3d9vertexshader.c`, on top of #2943), and about 30 variants and probes through a cut copy.
The code is unchanged (266 masked); the draft gets an `(r75c)` note.

**Found:**
- desc's piece from the prelit test to the switch's first two arms has the exe's blocks, but weight -2 (three uses,
  four loads: the entry and one reload per print). VC6 leaves it in memory and splits it. It needs weight 1 or more,
  so two more references to desc in the run that make no code. Symptom 2026-11-16-2320.
- Probes (volatile reads, not kept): before the useNormals and useTangents tests, weight 2 and the exe's registers for
  the three prints; at the switch head alone, the arms' piece takes eax, the two dcl_texcoord calls stop being
  cross-jumped, and the RwEngineInstance rotor string equals the exe's from the first arm to the end (238 -> 213 on
  the cut copy's masked score, the probe's load included). After a print's call they add nothing.
- With the SDK object's two FOGRANGE tests added, everything up to the prelit test equals the SDK object register for
  register, yet desc still isn't in eax there, so the SDK's text differs from the draft inside this run too.
- No weight change from: the switch's case order, nesting the tangent test inside the normal one, `!= 0` on prelit,
  `>= 2` on the DUAL arm. Splitting the texcoord0 case into two or three arms with the same body adds +2 per arm (eax
  at the prelit test with three) but VC6 keeps the extra arms.
- useTangents' slot: the exe orders the frame from 0x08 as useNormals, numWeights, the two -1 offsets,
  modulateMaterial, effect, fogMode, useTangents, normalizeNormals; ours has useTangents right after useNormals.
  Moving its declaration only reorders the initialising stores.
- The spot loop wasn't worked: in the logs numLightsGroup's inner-loop piece stays in memory while the `+ 2` offset's
  shared temporary takes ebx.

**Tools:** `build/r75c/` in the worktree: `vv.py` (variants as text replacements on a base copy, each compiled with
the colour log; prints the masked/unmasked scores and the register at the prelit test), `pr.py` (each colouring
round's ranges of one variable with their blocks and decisions), `pp.py` (one round's block dump), and r75b's
`sc.sh`/`cut.py`/`xh.py`/`h2.py` with paths changed. The rotor check is a one-liner over `llvm-objdump -r` output
(the register of each `mov reg, [RwEngineInstance]`).
