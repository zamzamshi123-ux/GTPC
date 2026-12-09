# VC6: statement shapes move a function's address temporaries together, so the parity between two sites holds

Family: order

**Symptom:** a VC6 sum's operand order depends on its `[tv<n>]` temporaries' numbers mod 4
([VC6's operand order](../decompiling.md#vc6s-operand-order)), and two sites in one function need different shifts.
In _rpD3D9VertexDeclarationInstWeights (752320, #2668), D3DCOLOR's remainder written
`dst[2] = 0xff; dst[2] = dst[2] - dst[3] - dst[1] - dst[0];` gets the SDK object's numbers. Written as four numbers
(D3DCOLOR's dst+1 and dst[0] reads, UBYTE4N's dst[2] and dst[1] reads) they are (1, 0, 3, 1). UBYTE4N then wants
(1, 0, x, 0) with x not 0. Its dst[1] has to move an odd step (3) against D3DCOLOR's dst+1. None of these did:
- 225 crossings of both remainders' statement shapes (one to three statements, starting from `0xff` or from the first
  term, chained `x = x - a` or `x -= a + b`). Each gives (1, 0, 3, 1) + k or (1, 0, 3, 3) + k for some k.
- Casts, compare spellings, `*(dst + 1)` for `dst[1]`, integer constants, a `const RwReal` scale local, and named locals
  in the cases between the two sites. Each either leaves the numbers alone or moves all four by the same amount.

The only odd steps found are a volatile read (an `op605` node) and D3DCOLOR's conversions held in named locals.
Locals let CSE forward the stored bytes into the remainder, so D3DCOLOR loses the loads the object has.

**Try:** before searching shapes for a pair of sites, take the four numbers mod 4 off the last `commute` line of each
site for a few shapes (`tools/logging-cl.py --vc6`, a few seconds a compile for this file), and look at the differences
between sites rather than the numbers themselves. If every shape keeps a difference's parity, no shape will reach the
target. What can still move it is a node that adds a temporary at only one site, such as a read that stays a read.
