# 2026-11-18: fm-3024, _rpD3D9VertexDeclarationInstTangent (754e20) cp.y and tangent-pointer forms

**Done.** Notes only. Both FAKEMATCH tags for #3024 stay: the volatile read of the x block's `cp.y`, and the `ta`, `tb`,
`tc` pointers. Each form below replaces the volatile read with a plain `cp.y` and keeps the pointers, unless the
table says otherwise. Each was scored with `try-func.py ... 754e20 --symbol __rpD3D9VertexDeclarationInstTangent`
(bytes off). The tagged text is 0.

| Form | Bytes off |
|---|---|
| plain `cp.y * (1.0f / cp.x)` | 438 |
| one `RwReal tangent` at triangle scope, assigned in all three blocks | 438 (same bytes) |
| the same with a dead `= 0.0f` initialiser | 438 (same) |
| only the x block assigns a shared `tangent`; y and z keep their own consts | 438 (same) |
| `RwReal recip` at triangle scope, `recip = 1.0f / cp.x; tangent = cp.y * recip;` | 438 (same) |
| no tangent local: `ta->x -= cp.y * (1.0f / cp.x);` three times | 438 (same) |
| `edge1, edge2, cp` at function scope | 438 (same) |
| only `cp` at function scope | 438 (same) |
| the x block crosses into its own `RwV3d cpx` | 438 (same) |
| `len = (RwReal)fabs(cp.x); if (len > 1e-12f)` | 438 (same) |
| a dead `cp.y = 0.0f;` ahead of the edge block | 438 (same) |
| `RwFabs(cp.x) > 1e-12f` (no cast) in the x block | 438 (same) |
| `RwFabs` with no cast in all three blocks | 442 |
| the x block's cross product written out with only `cp.x` and `cp.y` (no dead `cp.z`) | 540 |
| all three blocks written out that way | 195 (the x block is unchanged; the y and z blocks are closer) |
| `RwReal cpx, cpy` scalars, written out in all three blocks | 430 |
| every block sets all of edge1 and edge2 (u/v differences repeated), interleaved | 1069 |
| the same, x parts first | 1051 |
| the same on the tagged text (volatile kept) | 1075 |

**Learned.** VC6 compiles the x block the same way, keeping `cp.y` on the FPU stack, whatever the scope, sharing,
copy or dead initialiser. Read side by side, the SDK object puts exactly one of `cp.x` and `cp.y` through its slot in
each block. In the x block `cp.x` stays on the stack (it is the cross-block CSE of `edge1.y * edge2.z - edge1.z *
edge2.y`, duplicated with `fld st(0)`, and never stored) and `cp.y` goes to `[esp+40h]`. In the y block `cp.x` is stored
from that CSE (`fld st(2); fstp [esp+3ch]`) and read back for `fabs`, while `cp.y` stays. Ours does the y block the same
way, but in the x block it forwards both. So the question is why VC6 stops forwarding `cp.y` in the x block. None of the forms above changes that. The frame layout follows from it, with
the volatile `cp` at `[esp+3ch]` and plain at `[esp+54h]` (the slot order counts the extra memory references). Repeating
the edges' u/v differences in every block, which would break the CSE, is far worse (over 1000 bytes), so the
original shares them as written.

**Not done.** No natural form for the pointers was tried beyond the notes in #3024 (made only in the z block, or
only inside the if blocks: 203 / 92 instructions).
The next lever to try is the patched logging VC6 (2026-11-18-0940): log which forwarding or colouring step
drops `cp.y`'s x-block piece in the SDK object's shape.
