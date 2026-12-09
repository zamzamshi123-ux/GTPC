# VC6 orders a sum's terms by symbol number, and a bracketed operand goes first

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.

Family: order

**Symptom:** a RenderWare function (VC6) is the original's but for the order of a commutative operation's operands: the
terms of a sum added in another order (`lea ecx, [eax + edx]` adding another pair first), or a product's operands loaded
the other way round (`fld [b]; fmul [a]` against `fld [a]; fmul [b]`). Writing the terms in another order, or bracketing
the whole sum, changes nothing.

**Try:** run the logging compiler on the file (VC6's log has `commute` lines now, docs/decompiling.md "VC6's operand
order") and read the last line for that source line. A bracketed operand is a tree and outranks a bare one; between bare
operands of one kind the higher symbol number goes first (locals and parameters by the order the function first uses
them; VC6's own address temporaries `[tv<n>+0]` by `n` mod 4), and a tie keeps the source's order. Two matched from it:
`RwFreeListForAllUsed` (801e90) by setting `heapEntries` before `link` at the top, so `link` has the higher number and is
added first; `MatrixInvertGeneric` (7f2160) by bracketing only `src->pos.y` in pos.y's middle product and pos.z's x and y
products but not its z one. Earlier per-product bracket searches over the same lines had missed both.
