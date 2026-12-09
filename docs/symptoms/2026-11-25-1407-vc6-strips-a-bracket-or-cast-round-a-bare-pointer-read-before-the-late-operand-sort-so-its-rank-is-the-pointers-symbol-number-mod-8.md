# VC6 strips a bracket or cast round a bare pointer read before the late operand sort, so its rank is the pointer's symbol number mod 8

Family: order

**Symptom:** a VC6 product or sum has a bare read through a pointer, `p->x` at offset 0, on the wrong side, and
brackets or a cast round that read look like the lever, since a bracket round float arithmetic is a paren node that
outranks a leaf ([11-21-0652](2026-11-21-0652-vc6-a-real-cast-or-unary-plus-round-float-arithmetic-is-the-same-paren-node-as-a-bracket.md)).
The skin blends (#2715, #2762, #2799) have such reads in every normal line.

**Try:** don't bracket the read. A bracket or cast round a bare `[p+0]` read is folded away before the late commute
pass: `matrix->_21 * (originalNormals->x)` still logs `[_originalNormals$$2+0] 1.4007` with no `paren` (vcv,
2026-11-25, VC6 with the logging C2). A bracket round a `[tvN+0]` read, one through an address temporary, stays:
`(paren [tv263]) 2.c023`. So the late rank of a bare read is fixed by its pointer's symbol number, mod 8.
Parameters are numbered last to first (in the blends: stride 1, originalNormals 2, normals 3, originalVertices 4, and
so on) and the locals by first use
([VC6's operand order](../decompiling.md#vc6s-operand-order)). A pointer parameter's rank is set by the signature,
and an SDK function's signature is the SDK's. Only the temporaries a bare read ties with can move, through paren nodes
or an earlier statement's temporaries.

In Blend1Weight (7ca240, #2715) 36 bracket mixes of the normal's y line (each of its three products, the read alone
or whole) all gave the plain 2 lines. crQ's sixteen spellings of the same read (`(RwReal)`, unary `+`,
`(*originalNormals).x`, `((const RwReal *)originalNormals)[0]` and the rest) were all still a level-1 leaf for the same
reason ([11-21-0652](2026-11-21-0652-vc6-a-volatile-read-is-a-rank-lever-it-outranks-every-plain-read-and-the-fresh-load-follows-from-the-order.md)).
The same goes for a cast of a float local: sch found `(RwReal)scale` as the RW macros' scale argument in
CameraBuildPerspViewMatrix makes no node (2026-11-25, #2291).
