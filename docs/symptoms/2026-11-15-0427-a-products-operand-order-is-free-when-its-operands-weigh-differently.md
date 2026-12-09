# A product's operand order is free when its operands weigh differently; libGTASA's columns give the original's

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a matched sum of products such as `Z1 + AlongX * (Z2 - Z1) + AlongY * (Z3 - Z1)`, where libGTASA's rows put
the multiply's column after the difference's (`*` at 91, the load and `-` at 45 and 49, the next `+` at 100 on
WaterLevel.cpp:1484): the original wrote `(Z2 - Z1) * AlongX`. line-diff.py doesn't report it, as a statement wrapped
over several lines in both texts is only a `wrap` hunk (layout), whatever its columns.

**Try:** swap the operands to the order the columns give. cl 13 orders a product's operands by their Sethi-Ullman count,
so a difference against a leaf compiles the same either way round: all ten products of
`CWaterLevel::TestQuadToGetWaterLevel` (6e5bb0) and `TestTriangleToGetWaterLevel` (6e5e90) still match in the original's
order. Where the two counts tie, source order decides (#2555), so try-func the whole file. On wrapped
statements read the columns with `../gtasa-android/tools/lines.py ... --cols`; the order inside a column group is
the order the original evaluated, `(a - b)` first when its `-` sits left of the `*`.
