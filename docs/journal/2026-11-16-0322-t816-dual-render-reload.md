# 2026-11-16: t816, 816a80's missing pick is a reload of uvAnim

**Done:** `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80), with the rothook picker log against rpmatfx.lib's
object. The note goes at the top of the draft's comments. The code is unchanged and stays a draft.

**Learned:** at the UV call, uvAnim is matFXData's coloured eax, held until the matrix load, so a pick between the
dispatch and matrix loads can't take eax. The extra pick has to be the matrix load's base reloaded from uvAnim's slot.
A volatile read of uvAnim there gives the SDK object's registers exactly (3 off masked, all three from the kept reload).
Every non-volatile re-read is forwarded from eax (6 off). The C2 passes read right after the local assignment
(1070d607, 1070d947) only reassign registers. Symptom 2026-11-16-0322.

**Next:** find the VC6 pass, if one exists, that deletes a redundant reload of a stack slot into a register that
already holds it, and the source form that reaches it.
