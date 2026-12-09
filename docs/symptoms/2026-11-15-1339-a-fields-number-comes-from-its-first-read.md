# A struct field's symbol number comes from its first read

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a product of two struct fields, e.g. an inlined DotProduct's `v1.x * v2.x`, loads its operands in the
other order from the original's in one term only, and brackets, argument order or pad locals don't turn it. The
logging compiler's commute lines show each field as its own symbol (`_vecMove$10205+0$29`) whose rank is 32 times its
number, the higher loaded first.

**Try:** move the field's FIRST READ. A local struct's fields get their numbers when they're first read, not when
they're written or declared: in pass 1 from a pool that ends at $31, and once that is full from a late pool (here
$256 up), where fields read only through inlines (vecForward's in DotProduct) also land. sub_5d8590 (5d8590): with
`vecMove.x = ...; vecMove.y = ...;` and the move test reading x first, x and y were $29 and $31 and the move test
needed a bracket round x*x; building vecMove with `CVector vecMove(x, y, 0.0f)` and reading y first in the move test
gave y = $31 and x = $256, so x*x comes first with no bracket and the dot product's terms go z, x, y as the original's
do (4 -> 2 bytes). Pad locals at the top didn't move any of these numbers.
