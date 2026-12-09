# A dropped zero is cut down to a few blocks where another range holds the register a long range was picked for

Family: locals

**Symptom:** the original keeps 0 in ebx only over a few blocks inside a loop (`xor ebx, ebx` just before them) while
a bool lives in memory; ours keeps the bool in bl and makes those blocks' zero immediates or puts it in ecx. The colour
log has the zero's piece over the whole loop with weight <= 0 (so it goes to memory) and the bool taking ebx at its turn.
Extra references to the zero (probe stores) only make the long piece take ebx everywhere. In 5d9900
(`CCustomCarEnvMapPipeline::CustomPipeRenderCB`) the original also loads the inlined `AllocEnvMapPipeAtomicData`'s
`pData` into edi, where ours used eax.

**Try:** look at the picks UPSTREAM of the zero, for a range in those blocks that takes the wrong register. After each
pick, cl 13 (colour_insert_region_kills 1074ea54; read from its decompiled code, not fully worked out) groups blocks
into regions by the ranges live in them and puts kill points at the regions' edges for the ranges the pick dropped, so a short range holding that register in
the middle of a long one leaves a hole whose edges cut every dropped range on every path. In 5d9900, `pData` (the
inlined Alloc's local) preferred both eax (it was assigned `New()`'s result) and edi (it's sub_5d8590's argument), tied
and took eax. With New's result stored only into `*ppData` (`*ppData = New(); if (*ppData == NULL) return NULL; pData =
*ppData;`, as libGTASA's rows put it), `pData` prefers edi alone and takes it in the first pass; the next split cuts the
zero down to the three allocation blocks (weight 2), that piece takes ebx and the bool (free: ebx only) is dropped to
memory: 93 -> 36 lines off (67 -> 3 with the helpers kept out of line). Read each `prefer:` list in the pick lines:
a tie broken by register order (eax first) is a lever the source can tip.
