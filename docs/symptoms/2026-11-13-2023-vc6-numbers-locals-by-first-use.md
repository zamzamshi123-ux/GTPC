# VC6 numbers locals by first use, and the number orders an add's operands

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.

Family: order

**Symptom:** a RenderWare (VC6) draft whose only difference is an add's operand order: `lea ecx, [ebx + ebp]` after a
call where the original has `add ebp, ebx` into the dying operand's register, or `mov eax, [eax + ecx]` where the
original has `[ecx + eax]`. Declaration order, statement forms and the sum written either way round don't change it.

**Try:** read the VC6 log's `commute` line for the sum. VC6 numbers a function's parameters last to first, then its locals
in the order of their FIRST USE in the code (not their declarations), 1 to 31; later ones get numbers above the globals'
(the camera texture's locals in `_rwD3D9CameraClear` were numbered 256 up). A symbol ranks 32 times its number (a C2
temporary 64 times), and the sort puts the higher rank first. So change which local is used first: Android's order, the
single-name case before the path loop, made `ImagePathForAllFullNames` (8030c0) use `fullname` before
`pathElementLength`, which turned the sum into the original's add. In `_rwD3D9CameraClear` (7f7730) a function-level
`zTopRaster` used first in the swap chain's arm took number 16 instead of 261, so the extension's sum put the global
offset first, as the original does; without a `clearImage` local (the tests read `clearFlags`) the 31 numbers then
lasted to `rect.top`, whose comparisons with the adapter's mode otherwise turned round. Both match.
