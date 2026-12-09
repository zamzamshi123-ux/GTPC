# VC6: one float bracket renumbers the address temporaries of other switch cases, not in source order

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.

Family: order

**Symptom:** a RenderWare (VC6) byte sum such as `dst[2] = 0xff - dst[3] - dst[1] - dst[0];` subtracts its terms in
another order than the SDK object (some from memory, some loaded into al), and the `commute` line sorts them as
`_res` (a named inline result) against `[tv<n>+0]` reads ranked only by n mod 4 (0x0022, 0x4022, 0x8022, 0xc022).

**Try:** count paren nodes, not source position. In `_rpD3D9VertexDeclarationInstWeights` (752320) ONE bracket round a
float product in the D3DCOLOR case, `RwFastRealToUInt32((src->y * 255.0f))`, renumbered that case's temporaries
(967/1026 -> 968/1029) AND the UBYTE4N case's, further down (1445/1535 -> 1450/1604): 40 -> 4 lines off the SDK object,
with UBYTE4N then exact. Brackets in a LATER case moved the earlier case's numbers too, and brackets at different
products fall into classes that move every temporary the same way (D3DCOLOR y = D3DCOLOR w; D3DCOLOR z = UBYTE4N z;
UBYTE4N y = UBYTE4N w), so search counts per class, jointly, and read both cases' last `commute` lines. Brackets round
an integer operand (`- (dst[1])`) are no node and change nothing. Probe only: per-line bracket counts are not the
original's text (FAKEMATCH if kept in a match).
