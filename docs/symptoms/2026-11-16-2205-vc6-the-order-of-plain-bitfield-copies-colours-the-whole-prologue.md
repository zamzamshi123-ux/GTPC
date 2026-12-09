# VC6: the order of plain bitfield copies colours the whole prologue

Family: locals

**Symptom:** a RenderWare function copies several bitfields of one descriptor into locals at the top
(`numWeights = desc->numWeights; ... effect = desc->effect;`), and the prologue's registers are all different from the
original's even though every instruction is there: the original keeps the pointer argument in ebx up to an inlined
`memset` and the second argument in esi after it, where ours keeps the pointer in esi all the way, holds the
constant 1 in ebx (`cmp edi, ebx`, `and edx, ebx`, `mov [esp+18h], ebx`) and reloads the second argument into edx.
The byte loads differ too: the original has `mov dl, [ebx+2]` and `xor ecx, ecx; mov cl, [ebx+3]` both live at once,
where ours loads byte 3 into eax after byte 2's zero-extended copy is dead.

**Try:** every order of the copies; it takes seconds per order with a cut copy of the file (the prelude plus the one
function). In `_rpD3D9GenerateVertexShader` (75f0b0) the order with `effect` (byte 3) FIRST and the four byte-2 fields
after it gave the exe's prologue register for register (290 -> 266 masked): byte 3's value is then live alongside
byte 2's copy, byte 2's byte takes edx, the normalizeNormals temporary takes esi, and the pointer argument, left with
no free register at its turn, is split, so its first piece takes ebx and ends before `constant` takes ebx. The other
119 orders are all further off (up to 339). The SDK object has the same prologue, so the order needs no tag.

**Doesn't help:** spelling an induction offset another way (`base + 1 + i * 4`, `base + i * 4 + 1`, `i * 4 + base + 1`,
`base + (1 + i * 4)`, `4 * i`, `i << 2`): VC6 compiles all six the same, so when two offsets of one counter share a
temporary in ours (`lea ebx, [ebp-1]; lea ecx, [ebx-1]`) where the original works each out from the counter
(`lea ecx, [ebp-2]` ... `lea edx, [ebp-1]`), that is the colouring (the shared temporary got a register), not the text.
