# VC6 homes the struct member defined first of two live across a test, unless it's also live past the join

Family: floats

**Symptom:** a VC6 function stores one member of a local struct to its frame slot and reads it back as an `fmul`
operand, while the member computed just before it stays on the x87 stack, and plain code keeps both on the stack.
_rpD3D9VertexDeclarationInstTangent (754e20, #3024, d3d9vertexdeclaration.c:1581): after
`RwV3dCrossProduct(&cp, &edge1, &edge2)` the x block's `if (fabs(cp.x) > 1e-12f)` arm reads cp.y from `[esp+40h]`.
vcv ruled out a call or `__asm` between them
([11-25-1407](2026-11-25-1407-an-inlined-rwfastrealtouint32-is-an-asm-block-so-vc6-treats-it-as-a-call-for-memory-and-the-x87-stack.md)).

**Try:** look at which member is defined first. vcf (#4138, 2026-11-25; VC6 toys in `~/.cache/gtasa-pc/fm/vcf/m/`,
`lim.c` and `x/v1` to `v6`) found:

- VC6 names struct members as field symbols, one per member for the whole function (`_cp$84228+0$258`, `+4$260`), not
  as temporaries. They are register candidates on their own. In InstTangent the x block's cp.x is CSE'd into the y and
  z blocks, which copy it from `st(2)` to cp.x's slot. cp.z is dead.
- VC6 has no x87 colouring pass (no float ranges in its colour log). What decides a home, measured on the toy:

  | Toy | Homed |
  |---|---|
  | one block alone | cp.x homed, cp.y kept on the stack |
  | cp.x also read after the if | neither |
  | cp.y read after the if | cp.x |
  | y and z blocks (cp.x the CSE copy) | cp.x |
  | x block (cp.x the CSE value carried on) | neither |
  | x block with cp.y computed before cp.x (`CROSSYX`, `CROSSZYX`) | cp.y = the exe's x block |

  Of two members live across a test and used in its arm, the one defined first goes to its slot, unless it's also live
  past the join (here the CSE copy).
- The SDK's `RwV3dCrossProduct` defines x first, and in the x block x is the carried value, so nothing is homed. Written
  out with cp.y first (`cp.y = ...; cp.x = ...; cp.z = ...;`, or zyx, yzx, yx), the real function gets cp.y's home and
  the right then-arm (`fdivr [1.0]; fmul [cp.y]`), and with it the frame
  ([11-25-1543](2026-11-25-1543-vc6-orders-same-size-locals-by-memory-references-so-one-members-frame-home-can-reorder-the-whole-frame.md)).
  But it computes cp.y ahead of cp.x, stores edge1.x and edge2.x elsewhere and moves the CSE: 39 lines off, against
  29 for plain code. xyz written out is 73.
- None of 192 natural forms in vcf's sweep homes cp.y (edge statement orders, `fabs` as float, double or `||`, the
  tangent as `cp.y * (1 / cp.x)`, `cp.y / cp.x`, a reciprocal local or written at each use, the macro bracketed or
  plain, edges updated in one or two statements per block). Nor do cp at function scope, read after the loop, set
  before the loop, a dead member store first or the cross product written twice.

So #3024 is blocked: the exe homes the x block's cp.y while cp.x, computed first, stays on the stack, and in VC6 only
the member defined first is homed. Every readable spelling of the SDK cross product defines x first. Main's comment
says this since #4138.

**Issues:** #3024 proved blocked (closest readable: plain, 29 lines; cp.y written first, 39).
