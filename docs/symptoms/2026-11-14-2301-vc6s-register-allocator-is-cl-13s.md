# VC6's register allocator is cl 13's, and a `memory` line can be a deferral

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** reading a VC6 colour log with cl 13's rules in mind, and wondering which of them carry over. Read from VC6's
`C2.DLL` (`1073122d` and the routines it calls; names in the IDB copy under `~/.cache/gtasa-pc/ida/vc6r/`): the priority
is cl 13's ([11-14-1113](2026-11-14-1113-a-register-priority-is-block-weight-times-ranges-in-the-block-times-cost.md)),
block by block `w * n * c` for each range referenced and `-w * n` for each range live through unreferenced, with `w` 1
shifted left by the loop depth, `n` every range of the class referenced in the block (the precoloured and the
uncandidate ones too) and `c` 2 per definition or use of a variable, 0 or 1 per use of a constant (1 only when the other
operand is in memory). The list is sorted by `prio`, then by `order`, both highest first, and an exact tie puts the range
inserted later in front, so the higher-numbered goes first (`10708a6e`). The pick takes the lowest score in the order
`eax ecx edx esi edi ebx ebp`; a range across a call has no `eax ecx edx`, so callee-saved registers go `esi`, `edi`,
`ebx`, `ebp`; its own preferences lower a register by their weight, and every neighbour not coloured yet with a positive
weight raises its preferred registers by theirs and its last free register by 100 times its weight. Three tiny cases gave
cl 13's colour log line for line, and summing the `block`/`uses`/`live` lines reproduces the logged `prio` exactly
(`_rwD3D9DecompressDXT3`'s row counter -24 and texel counter 280, `_rpD3D9GetVertexShader`'s index 72 and low 74). VC6
has no x87 stack allocator, and no `dropped` line: it unlinks those ranges when it colours again.

**Try:** use cl 13's arithmetic on VC6 logs, with one correction: a range whose weight isn't positive goes to `10743332`,
which takes its preferred register if `weight` plus one reference's cost is still positive and that register is free,
else the first time only moves the range to the end of the list (variables by weight, constants last), so a `memory`
line followed by another `node` line for the same id was a deferral; only the last one for an id leaves it in memory.
In `_rpD3D9GetVertexShader` (75eed0) the search's low (prio 74, order 39) is coloured before index (72, order 67,
prefers esi) and takes esi: the original needs index 2 higher (a tie goes to index on order) or low 2 lower.
