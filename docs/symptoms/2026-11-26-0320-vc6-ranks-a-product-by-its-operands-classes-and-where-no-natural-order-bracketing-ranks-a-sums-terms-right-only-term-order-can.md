# VC6 ranks a product by its operands' classes, and where no natural-order bracketing ranks a sum's terms right, only term order can

Family: order

**Symptom:** a VC6 float function (RenderWare) still needs a `volatile` read for one product's load order after the
groupings of
[11-26-0033 rank](2026-11-26-0033-vc6-grouping-a-sums-first-two-terms-in-the-statement-that-makes-an-address-temporary-renumbers-it-so-a-plain-bracket-can-replace-a-volatile-rank-read.md),
and bracket searches stall a few lines off. `_rpD3D9SkinGenericMatrixBlend2Weights` (7ca410, #2799, main's
skind3d9generic.c:255, still with D3D9SKINVOLATILE) is the case.

**Try:** model the ranks from the logging C2's commute lines, find the product no bracketing can place, and change the
term order there. v6r and b2w (round 4b, no PR; kits in `~/.cache/gtasa-pc/fm/v6r/k/` and `fm/b2w/k/`) measured this
model:

- **Classes.** A node's rank is `SU.(class << 14 | low bits)`. A late temporary tvN is class N mod 4 (the `(n mod 4) *
  4000h + 7` of [VC6's operand order](../decompiling.md#vc6s-operand-order)). Bare `originalVertices` and `matrix0`
  reads are class 2, and bare `originalNormals` reads class 1.
- **Products.** A product loads its higher-class operand first, and a tie loads the matrix. The exe's load orders give
  32 such constraints, and v6r's `k/cls.py` checks them off the logs, far cheaper than a byte diff. A product's own
  class is (loaded class + 2 × other class) mod 4, on all 30 cells b2w measured.
- **Sums.** A sum's terms are sorted by SU and class, highest first. On an exact tie the later term comes first (b2w:
  104.005a against 104.005a). decompiling.md's "a tie keeps the source's order" is about a product's two operands, not
  about a sum's terms.
- **Leaf brackets.** A bracket round a member read at a nonzero offset is a paren node of SU 2, which outranks every
  plain read. It forces that operand to be loaded, as a volatile read does, and lifts the product one SU (bare 103, a
  bracketed product or one with a paren operand 104, both 105). Round an offset-0 read (`(matrix0->_11)`,
  `(originalNormals->x)`), VC6 drops it: no node, no effect.
- **First temporaries.** Statement 0's `matrix0+4`, `oV+4`, `matrix0+8` and `oV+8` are tv559, 563, 567 and 571, all
  class 3. That held through 21 prologue, declaration and local variants (b2w) and every bracketing inside the
  statement (v6r). Only dropping the `matrixIndices` local moves them, and that breaks the integer code (311 to 329
  lines off). Don't search prologue spellings for it.

**The wall.** The one-bone normal x (statement 3) and its weighted twin: the exe adds the z-product, then the x-product,
then the y-product, and the y-product loads `originalNormals+4` first.

1. `matrix0+4` is class 3, the maximum, so the y-product needs a leaf bracket on `(originalNormals->y)` to load the
   normal first. That lifts it to at least 104, class (cC + 2) mod 4.
2. The x-product reads offset 0 only, so its rank is fixed (104.005a bracketed, 103 bare).
3. The exe adds x before y, so x must outrank y. At best they tie exactly, and then the later term, y, wins.

Every grouping in natural order puts y before x or with it. So no natural-order text gives the exe's normal x. b2w's
best natural-order form is 4 lines off (`fm/b2w/formN4.c`), and everything else in it is exact.

Term order does it. Add the y-product last: `(matrix0->_11 * originalNormals->x + (matrix0->_13) * originalNormals->z)
+ matrix0->_12 * (originalNormals->y)`. b2w found 8 such statement-3 texts, and two whole forms match 7ca410 with no
volatile:

- **Form A** uses x, z, y in that normal and its twin only, and passed every gate.
- **Form B** uses x, z, y in all six normal sums, with the points in natural order.

The points can't follow (x, z, y, +t there stalls at 16 lines), so no form uses one term order everywhere. Both forms
pass the bracket standard
([11-26-0320 brackets](2026-11-26-0320-a-bracket-is-honest-as-one-pair-or-as-the-sdks-own-macro-text-and-a-pad-only-when-nested-or-counted-whatever-the-bytes-need.md)),
and only the term order is chosen for the bytes. Neither was landed, because whether x, z, y counts as readable for a
matrix-vector sum is the maintainer's call. Both are posted on #2799 (`fm/b2w/formA.c`, `formB.c`).

**A false start.** v6r's lead was term order in statement 0, from 12 of 768 permuted forms that gave the exe's
statement-0 code. b2w found that they matched only the first six fld/fmul lines. All 12 group the x-product with the
translation, so they add the translation second where the exe adds it last, and none of 1152 statement-0 forms gets
past exe line 26. Statement 0 is reached in natural order with leaf member brackets: `(m->_11 * v->x) + m->_12 *
(v->y) + m->_13 * (v->z) + m->_14`. v6r also took `oV+4` to be class 0 because it is made right after `matrix0+4`, but
their numbers are 4 apart.

Search tips. Tie statement i to statement i+6, the weighted arm's same sum: VC6 hoists matrix0's point x above the
weight test by CSE, and an untied statement 0 breaks the hoist (+30 lines). After the first blocked site, score a form
by its first difference outside the blocked lines (b2w's `first2`), or the beam ranks by total lines and stalls (10
lines against 4). The rank file's "61 wrong loads to 8" for #2799 used leaf brackets round single operands and doubled
product pairs, and doubled pairs are nested, a padding count.

The lever has nothing to act on in the other VC6 tags (v6r):

- **#2668.** Integer remainders drop C-neutral brackets. All 36 groupings give one disassembly, 13 lines off.
- **#3024.** The tag is a frame home, not a rank.
- **#2291.** The tagged count is the scheduler's. It needs 34 and 35 paren nodes, and the readable maximum is 32 and
  33 per half
  ([11-25-1407](2026-11-25-1407-vc6s-camerasync-region-count-needs-a-paren-node-between-each-products-fmul-and-its-store-and-no-single-readable-pair-sits-there.md)).
  pos.z gets the exe's order in 344 of 688 forms, but pos.x, pos.y and pos.z never get it together.

**Kit.** r4e's batch scorer (`fm/r4e/h/lscore.py`) masks the exe's relocated dwords with the reference object's
relocation list, which it looks up by the variant's symbol name. The batch variants are named `__v_<md5>`, which no
reference object has, so for a function with relocations every variant got a garbage score (the matching text scored
64). v6r's copy (`fm/v6r/h` and `k`) takes `LSREF=<reference obj>` and `REFSYM=<its symbol>`. Set both for any function
with relocations, such as InstWeights and InstTangent. The skin blends have none, so r4e's scores stand. b2w's
`h/lsall.py OBJ ADDR PREFIX` scores every function in one object in one pass, with no relocation masking, and its
`k/b2s.py` generates Blend2Weights forms over term order, grouping, product brackets, operand order and leaf brackets.
