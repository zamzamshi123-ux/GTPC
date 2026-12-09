# 2026-11-16: _rpD3D9GenerateVertexShader (75f0b0) guided by the SDK object, 605 -> 290 masked

**Done:** the draft of `_rpD3D9GenerateVertexShader` (`src/RenderWare/driver/d3d9/d3d9vertexshader.c`), compared with
rpworld.lib's `d3d9vertexshader.obj` statement by statement. The old note called that object a later revision; it's
not. It differs from the exe only in two `_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_FOGRANGE` tests (the range
fog constant and "dp4 oFog"), which the exe lacks, and in a few registers. Masked (registers and esp slots):

| Step | Masked |
|---|---|
| start | 605 |
| the jcc patch (`numTexCoords > 0` x3, skinning loops' mad arm first, light loops inside their count's test with the 4-first clamp) | 438 |
| effect switch: ENVMAP's arm ahead of BUMPENVMAP's and BUMPMAP's, as the object lays them out | 356 |
| directional constant from `base * 2` (FAKEMATCH #2898) | 354 |
| the -1 offsets initialised at their declarations, ahead of the descriptor's fields | 348 |
| `numConstantsEffect` local (FAKEMATCH #2898): the scratch rotor back in step | 294 |
| `function` local for GetBufferPointer (FAKEMATCH #2898) | 290 |

**Left (all colouring):** the prologue (the object has desc in ebx and modulateMaterial in esi; ours desc in esi and
the constant 1 in ebx); desc kept in eax from the prelit test into the texture coordinate switch, without which our
two arms load RwEngineInstance into the same register and the cross-jumper merges their rwsprintf calls into one; the
spot lights' first loop (numLightsGroup in ebx in the object, on the stack here, with a `+2` temporary taking ebx).
Tried without effect: the order of the five descriptor field copies (24 orders, none better), declaration order,
`static` for D3D9NumConstantsEffect, nested ifs for the effect constants, other spellings of the spot offsets, and a
running constant in the spot loop (worse).

**Tools:** `build/a75/` in the worktree has `h2.py` (masked diff of two objects with relocation names), `rot.sh`
(the RwEngineInstance register string of both), `qv.sh` (a variant through the logging VC6, ~13 s) and `pieces.py`.
