# A pair that contains another isn't nested, so single plain pairs, each needed alone, pass the bracket standard even where the columns rule them out

Family: order

**Symptom:** a fix replaces a tagged bracket nest with several single pairs that the bytes need, as #4192 did for
CastShadowEntityXY (7086b0, #2735):
`pToList[C].z = (-(((pToList[C].x * normal.x) + (pToList[C].y * normal.y)) - NormOffSet) / normal.z);` (main's
Shadows.cpp:1735-1739), with product and sum pairs in the world transform after it. Are those pairs plain, or a pad?

**Try:** apply [the bracket standard](2026-11-26-0320-a-bracket-is-honest-as-one-pair-or-as-the-sdks-own-macro-text-and-a-pad-only-when-nested-or-counted-whatever-the-bytes-need.md)
with aud82's reading of its third question.

- **Nesting means two pairs on the same content, not one pair inside another.** #4192's plane-z form has five pairs on
  five different subexpressions: the whole right-hand side, the original's `-(..)`, the sum A + B, product A and
  product B. Containment is normal: the SDK's RwV3dDotProductMacro, and #4178's Blend2Weights, put product pairs inside a
  grouping pair. The old form's `-((..))` and `(((..)))` were nested, the same content doubled and tripled, and those are
  gone.
- **A count pad is a number of pairs there only to pay a count. Test each pair alone.** aud82 removed one pair at a time
  and ran try-func on the whole file (`fm/aud82/kit/rm1.py`). Without the first plane product's pair, the sum's or the
  whole right-hand side's, it is 1 byte off at +129a. Without the second product's, 21 bytes at +1082. Removing any one
  transform pair changes the code (`.bss` and data move). Only the symmetric x and y first-product pairs can go together.
  So all 10 are needed one at a time, as #4178's 53 of 54 were, and unlike #2291 or #4161's nested counts.
- **Each pair is a plain kind**: a product pair, a first-two-terms grouping, or a whole-RHS pair. Whole-RHS pairs were
  accepted in #4035 and #4127. v6n's aside that whole-RHS pairs are padding by aud65's standard has no basis in aud65's
  result or in the published standard.
- **The columns may rule a pair out, and it still passes.** colfit with libGTASA's line layout (`fm/aud82/cf/`) fits the
  bracket-free text to every row at libGTASA's 3030-3032 and 3040 (3041 is a uniform +8 off, as the first operand is
  longer). Against those rows #4192's pairs move columns: on libGTASA's 3030 the `-` by 1 and `.x` and `*` by 3, on 3031
  the `-` after `normal.y` by 3, and on 3040 and 3041 every row by 4 to 6. Only the whole-RHS pair fits, as `=(-(`. The
  2026-11-24 ruling allows a readable form that libGTASA contradicts, as with #4127's xy_normalised. A comment should then
  say the columns rule the pairs out, not only that they aren't in them.

aud82's verdict was honest, and #2735 stays closed. One judgement call is left for the maintainer: PC's similar sums
elsewhere in the function (ForwardTX..BaseTY at main's Shadows.cpp:1309-1317, the lerps) are bare, so the transform's
uniform pairs are natural C but not the function's own style.
