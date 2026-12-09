# VC6: a volatile read is a rank lever; it outranks every plain read, and the fresh load follows from the order

Family: order

**Symptom:** a RenderWare (VC6) FAKEMATCH reads a value through `*(volatile T *)&x` to get the SDK object's operand
order: the skin blends' D3D9SKINVOLATILE (#2715, #2762, #2799) and _rpD3D9VertexDeclarationInstWeights' D3DCOLOR
remainder (#2668). crH's note (2026-11-20-0330) described the volatile as "a fresh load into a scratch register". In
these sites that load isn't what the volatile is needed for. What it changes is the operand's rank in VC6's
`commute` log (`tools/logging-cl.py --vc6`, one-file harness, crQ 2026-11-21):

- **How VC6 ranks operands.** A commutative node's operands are sorted by rank, highest first. In a float product the
  first one is loaded (`fld`) and the other is the memory operand. In the first pass (before CSE) an address with an
  offset, `[(add p #k)+0]`, is level 102 with a low part of `(symbol+1)*32 + 7 + 2k`, and a bare `[p+0]` is level 1.
  In the late pass each CSE temporary `[tvN+0]` and each bare `[p+0]` is level 1, and the low part's class comes from N
  mod 4 (floats `1.0007`, `1.4007`, `1.8007`, `1.c007`; bytes `2.0022` to `2.c022`). Equal ranks keep the first pass's
  order. Parameters are numbered last to first (stride 1, originalNormals 2, ...), then the locals in declaration order
  (`_matrixIndices$9`, `_matrix$10`).
- **What the volatile does.** A volatile read is an `op605` node. It ranks `0.0000` in the first pass, `2.401d` in a
  late float product and `1.001b` in a byte sum. So it outranks the plain reads only in a float product, where a
  plain read is 1.x. In the byte sum below, the plain reads (2.x022) and dst[3]'s `_res` (2.451b) outrank it, and the
  volatile puts the reads last. In Blend1Weight's normal y line (7ca240) the plain
  `matrix->_21 * originalNormals->x` is a tie (`[tv301]` 1.4007 against `[_originalNormals$$2+0]` 1.4007), and the tie
  keeps the first pass's order, where the matrix read (102) beat the bare pointer (1). So `fld [eax+10h]`, and the
  volatile's 2.401d gives the exe's `fld [esi]`. Sixteen plain spellings of the read compile to the plain code: the
  operands swapped, with or without brackets, `originalNormals[0].x`, `(*originalNormals).x`,
  `((const RwReal *)originalNormals)[0]`, `*(const RwReal *)originalNormals`, `*&`, `(RwReal)`, `(RwReal)(double)`,
  unary `+`, `matrix->m[1][0]`, a non-const or `void *` cast pointer. Each of them is still a level-1 leaf.
- **The byte chain.** `dst[2] = 0xff - dst[3] - dst[1] - dst[0]` is one sum, `255 + -dst[3] + -dst[1] + -dst[0]`.
  Plain, the forwarded dst[3] (the inlined RwFastRealToUInt32's `_res`, 2.451b) ranks under both reads (2.c022 and
  2.8022), so it comes last. The volatile reads (1.001b) go under it, so the order is dst[3], dst[1], dst[0]. The
  object's `mov al, [ecx]; sub bl, al` loads come from that order, not from the volatile. With rwsdk3's probe bracket
  round `src->y * 255.0f` the plain reads go after dst[3] (`_res`, `[tv1029]` 0x4022, `[tv968]` 0x0022), and both are
  loaded into al once dst[3]'s al is free, with no volatile. That's 4 lines off, with dst[0] before dst[1]. While al
  still holds dst[3], VC6 folds a read into `sub bl, [mem]`, and in UBYTE4N's plain remainder it does both in one line.
  Eleven more spellings don't give the object's order: the `-=` split (6 lines off, or 6 with UBYTE4N split too), a
  `const RwUInt8 *` or `RwInt8 *` cast, a pointer copy, a u8 or u32 accumulator, a 16-bit read of both bytes (9),
  `~(sum)`, `0xff - (sum)` and `(0xff - dst[3]) - (dst[1] + dst[0])` (13 or 14, the plain order).
- **InstTangent's cp.y (#3024) is the other kind.** There the object gives cp.y a frame slot (`fstp [esp+40h]` after
  the cross product, then `fmul [esp+40h]`) and keeps cp.x on the x87 stack. Plain reads keep both on the stack. The
  volatile read is folded into fmul's memory operand there, so a float volatile isn't always loaded into a register
  first. Eight new plain shapes give the plain code: `((const RwReal *)&cp)[1]`, `*(RwReal *)&cp.y`, a pointer to cp, a
  union, a reciprocal local, and cp declared first, last or at the do loop's level. `RwReal tangent = cp.y; tangent *=
  ...` is worse (33 lines) and a `volatile` tangent is 103.

**Try:** before looking for a "fresh load" spelling, read the site's `commute` line: if the volatile only moves an
operand's rank, the original's text changed a rank, so look for something that renumbers the temporaries (a paren node,
an earlier statement's temporaries) or changes a pointer's symbol number. A bare `[p+0]` read can't outrank a level-102
`(add p #k)` read in the first pass, so a pointer-type cast, an index or brackets round it can't move it. Where the
object really keeps a value in a frame slot (#3024), it's an x87-stack or memory-residence question, not an order one.
The kit is `~/.cache/gtasa-pc/research/crQ/h/` (vc.sh, score.py, `prun.py` parallel variants, `lscore.py`
instruction-line diffs masked with a reference object's relocations), and the variant files are in `t/`, `vd/` and
`m/`.

**What can't renumber (vcv, 2026-11-25).** Of the Try's two routes, a pointer's symbol number is out for the skin
blends, as their pointers are SDK parameters numbered last to first, and a bracket or cast round a bare `[p+0]` read is
folded before the late sort
([11-25-1407](2026-11-25-1407-vc6-strips-a-bracket-or-cast-round-a-bare-pointer-read-before-the-late-operand-sort-so-its-rank-is-the-pointers-symbol-number-mod-8.md)).
A re-read forced by aliasing (a store, a call, an `__asm` block, a struct copy) keeps the first read's address
temporary and so its rank
([11-25-1407](2026-11-25-1407-a-vc6-re-read-forced-by-aliasing-keeps-its-address-temporary-so-only-volatile-gives-a-read-a-rank-of-its-own.md)).
That leaves paren nodes or earlier statements' temporaries. vcv proved #2668, #2715, #2762 and #2799 blocked on that.
