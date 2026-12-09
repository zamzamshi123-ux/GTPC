# VC6: a value packed back into its own variable keeps its register, and three callee-saved registers rotate without it

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft under VC6 has three callee-saved registers rotated through the whole function
(`instancedData`, the effect data and the shinyness in ebp, esi, edi for the original's edi, ebp, esi), and where a
byte is spread over a colour's four bytes the original ends the chain in the source's own register
(`mov ecx, esi; shl ecx, 8; or ecx, esi; shl ecx, 8; or ecx, esi; shl ecx, 8; or esi, ecx; cmp esi, -1; jae`), where
the draft builds it in a new one and tests `je`.

**Try:** assign the packed value to the variable it's made from, with no second local, and compare as the original
does: `shinyness = (shinyness << 24) | (shinyness << 16) | (shinyness << 8) | shinyness; if (shinyness < 0xFFFFFFFF)`.
With a `shinynessColor` local the three registers rotate (94 lines of diff in `_rpMatFXD3D9VertexShaderAtomicEnvRender`,
816310); with `!=` only the jump differs. Both functions that do it (816310, and `_rpMatFXD3D9AtomicMatFXEnvRender`,
813a10) matched with this.
