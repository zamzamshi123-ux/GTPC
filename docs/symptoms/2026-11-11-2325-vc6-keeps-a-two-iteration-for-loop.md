# VC6 keeps a two-iteration `for` loop that cl 13 unrolls

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: loops

**Symptom:** code written for cl 13 has `j = 0; do { ... } while (++j < 2);` where Android has `for (j = 0; j < 2; j++)`,
as cl 13 unrolled the `for` and the original keeps the loop (docs/symptoms/*cl-unrolls-a-two-iteration-loop*, FAKEMATCH
#823 and #440).

**Try:** in a file built with VC6, put the `for` back. `GenBumpedTextureName`, inlined into `_rpMatFXTextureMaskCreate`
(810830) and `RpMatFXMaterialSetBumpMapTexture` (812160), matched with Android's `for` under VC6.
