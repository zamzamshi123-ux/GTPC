# gb4: two drafts closer by writing a float sum with its steps in parentheses

## Done

- `CPlane::PreRender` (6c94a0, #279): 58 instructions off to 53. The skirt's average wheel height,
  `(((h3 + h1) + h2) + h0) * 0.25f`, gives the original's order of the four loads; a flat sum in any order gave
  h2 + h0 + h3 + h1.
- `CTrain::ProcessControl` (6f86a0, #284): 131 instructions off to 123. The bend test's dot product written out as
  `(x + z) + y` gives the original's z, x, y (DotProduct gives z, y, x), and the static-frame test written as
  CAutomobile::ProcessControl's (`<=`, `<=`, `<`, then the negated damage test) gives its `test ah, 1` compares.

## Learned

- 2026-11-11-1503's fully parenthesised product works for sums as well: cl keeps the grouping of explicit
  parentheses. The four plain loads `(((h3 + h1) + h2) + h0)` come out in written order; the three products
  `(x*x + z*z) + y*y` come out z, x, y (the inner pair right operand first), so try every grouping rather than
  reasoning out one. All six groupings `(a + b) + c` and three `a + (b + c)` were compiled for the dot product.

## Left

- 6c94a0: the skirt blends' x87 order and the x term of two DotProducts.
- 6f86a0: the node loops' registers and slots, the average speeds' operand order and the buoyancy tail's epilogue.
- Tried and released without a change: `6cdcc0` CQuadBike::ProcessControl (#280) and `743cd0`
  CWeaponInfo::GetSkillStatIndex (#331), as their issue comments say.
