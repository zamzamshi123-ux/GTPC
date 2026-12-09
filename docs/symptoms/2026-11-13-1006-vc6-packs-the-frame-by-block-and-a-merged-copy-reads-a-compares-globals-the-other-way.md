# VC6 packs the frame by block, and a merged copy reads a compare's two globals in the other order

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** (a) a RenderWare draft's frame is 4 or 8 bytes off the original's with the same code, and the locals sit in
other slots (dead arguments' slots among them). (b) One instance of a macro that compares two globals
(`RwD3D9SetPixelShader(BumpMapPixelShader)`: `_rwD3D9LastPixelShaderUsed != shader`) loads them in the other order
(`mov ecx, [last]; mov eax, [shader]` for the draft's `mov eax, [shader]; mov ecx, [last]`), while every other instance
in the function is right.

**Try:** (a) move declarations between blocks: under VC6 the block a local is declared in decides what it can share a
slot with. `_rpMatFXD3D9AtomicMatFXBumpMapRender` (814460): with the lock's three locals at the top of the function and
`zWriteEnable` in the two-pass block the frame is 0x1c; the three in the `if (bumpTexture != NULL)` block changes
nothing by itself; `zWriteEnable` beside them gives the original's 0x20 and every slot (`tools/il-dump.py --function`
lists them); with everything else as it was, the two blend functions at the top of the function gave 0x24 and all
three of that block's locals there 0x28. (b) the instance was two in the source, which VC6
merged: the pass drew with `BumpMapPixelShader` both where there's no environment map and where its shinyness is zero
(`if (envMap) { shinyness = ...; if (shinyness) {...} else { plain } } else { plain }`). One copy after
`shinyness = 0; if (envMap) shinyness = ...; if (shinyness) ... else ...` reads the two globals the draft's way.
814460 matched with both.
