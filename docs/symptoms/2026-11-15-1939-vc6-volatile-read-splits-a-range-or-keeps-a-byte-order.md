# A volatile read moves one use of a variable out of VC6's register allocation

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** under VC6 (RenderWare), a variable takes the one free register over its whole range where the original
splits it (a register for some uses, its slot for others: `imul ecx, [esp+1ch]` against ours `imul ecx, edx`), or a
chain of byte subtractions comes out in the wrong order because VC6 sorts its operands by rank.

**Try:** read that use through `*(volatile T *)&x`. VC6 still keeps the variable in a register for its other uses (a
volatile read doesn't make it address-taken for the allocator), so the volatile use becomes a plain scratch load and
the rest of the range shrinks. RpGeometryCreate (74ca90) matched with the two range tests reading numVerts through one
volatile copy (`RwInt32 nv = *(volatile RwInt32 *)&numVerts;`), which left numVerts' own range with only the size uses
and put it in memory, plus numTriangles' size read through volatile. VC6 won't fold a volatile read into an
instruction's memory operand (`imul`, `sub`): it loads it into a register first, so put the volatile on uses the
original loads anyway. In _rpD3D9VertexDeclarationInstWeights (752320) volatile byte reads of the remainder's operands
gave the SDK object's `mov al, [ecx]; sub bl, al` order. Within one expression volatile reads have no sequence point,
so they don't fix a float sum's term order (the skin blends: every product's first operand right, terms still sorted).
These forms are FAKEMATCHes (#2666, #2668).
