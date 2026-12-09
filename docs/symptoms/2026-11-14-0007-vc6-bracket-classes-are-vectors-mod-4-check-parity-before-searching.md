# VC6: bracket classes are vectors mod 4, so check them for parity before searching their counts

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.

Family: order

**Symptom:** a RenderWare (VC6) draft is a few lines off its SDK object because two or more sums sort their
`[tv<n>+0]` reads by n mod 4 (2026-11-13-2240), and searching bracket counts at the known sites never gets every sum
right at once.

**Try:** measure each bracket class once and solve, before compiling combinations. One compile per class, reading the
temporaries' numbers off each sum's last `commute` line, gives the class's vector: how far one bracket pair moves each
temporary mod 4. In `_rpD3D9VertexDeclarationInstWeights` (752320) the four temporaries (D3DCOLOR dst+1 and dst[0],
UBYTE4N dst[2] and dst[1]) moved by (1,3,1,1) for a bracket at D3DCOLOR's y or w, (1,3,3,3) at D3DCOLOR's or UBYTE4N's
z, (0,0,0,2) at UBYTE4N's y or w, and (1,1,1,1) at any later case's product (also FLOAT4's `(src->w)` copy and DEC3N's
`(src->z)` compare). Write the ranks the SDK object needs as conditions mod 4 and enumerate: here D3DCOLOR's pair
always differs by an odd amount, and the condition that puts it right makes UBYTE4N's dst[1] odd where it must be 0,
so no count of these brackets can match it (as the 64-combination search before had found the hard way). What's
needed is a node of another class: one that moves the one temporary by an odd amount against the others.

Also seen:
- A temporary's number can jump by 32 between variants (1604 in one, 1572 + k in the others): another pool, the same
  number mod 4, so the vectors still add.
- Not nodes: brackets round a float compare's operand (`(src->x) >= 1.0f` in D3DCOLOR and UBYTE4N), round FLOAT1's
  copied float, `(RwReal)(255)` for `255.0f`, and the order of an integer remainder's terms.
- The SDK's `RwV3dDotProduct` nests `((x + y) + z)`, so its z term is always added last. `_rpD3D9SkinGenericMatrixBlend1Matrix`
  (7ca330) went 42 -> 22 with each row as `RwV3dDotProduct((const RwV3d *)&matrix->_11, v)`, but the SDK object adds
  some lines' z term second or first, so those lines are flat sums in the original.
