# 2026-11-16: asm26, _rpD3D9SkinGeometryReinstance matches; RenderWare drafts read with registers masked

**Done.** `_rpD3D9SkinGeometryReinstance` (7c90d0) matches rpskin.lib's skind3d9instance.obj (= the exe) under VC6.
Read with registers and slots masked, its gap was four statements: the tangents' lock mask (VERTICES |
TEXCOORDSALL, `0FF2h`), a counter of its own for the texture coordinates loop, the remap clamp written through skin
with the loop's pointer read after it, and a memset for lockedVertexBuffer. A sweep of the prelight setup's statement
orders and a colour pointer local did the rest; those two forms are tagged FAKEMATCH (#2854).
`_rpD3D9SkinAtomicCreateVertexBuffer` (7c9680) gets the same mask fix (its tangents' stream test is DYNAMICPOSITIONS |
DYNAMICTEXCOORDSALL, as in D3D9AtomicDefaultInstanceCallback) and stays a draft.

**Learned:** symptom 2026-11-16-1453. Masking registers and slots shows what the source says differently, and in
7c90d0 that was everything: the colouring the earlier passes chased followed from those statements.

**Not matched** (dated notes added where there was something new):
- 7c9680: the CPU-skinned branch's normals `+=` and `|=` are folded into the positions' stores here (24 and 6) and not
  in the SDK object, which leaves its 4 and 12 in registers and takes numStreams' register. Writing the positions'
  stores through resEntryHeader stops the folding (375 -> 216 lines) but not with the SDK's addresses; 162 forms of
  that branch tried.
- 754e20: two shapes under the registers: the strip arms' minVert reloaded in each arm and after the join, and the x
  block storing cp.y where the y and z blocks store cp.x. Both look like more pressure in the inner loop; the
  colouring requirement stands.
- 761170, 8149e0, 759790, 763310: masked, what's left is constants in registers against immediates (761170), the
  known frame order (8149e0), the hoisted ?: (759790) and the error-path layout (763310). Nothing new; no notes added.
- 75e5e0 and 80e270 not taken (zsrv's live claims); 75f0b0, 81f360 and 816a80 skipped as asked.

**Next:** run the masked diff on every remaining RW and game draft, and look for immediates and stores that differ
before reading any log.
