# 2026-11-11: FromSubtract for three written-out dot products and squares

**Done:** #733 (`CEntity::ProcessLightsForEntity`), #891 (`CAutomobile::ScanForCrimes`) and the vDir part of #873
(`CTaskComplexFleePoint::CreateNextSubTask`) take Android's `DotProduct` / `MagnitudeSqr` calls on a difference built with
`FromSubtract`.

**Learned:** docs/symptoms/2026-11-11-1716-fromsubtract-sets-an-inlined-dot-products-term-order.md. A parenthesised or
reordered `DotProduct` in Vector.h isn't the answer for #454 and #907: it flips natural users elsewhere.

**Next:** #454's three sites and #907 still need a form; #454's IntersectRay matches with `CVector vp; vp = v - p;`, which
is another workaround, so it wasn't taken.
