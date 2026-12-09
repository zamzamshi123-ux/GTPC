# An inline's argument temporary takes the free number a split member wanted

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: order

**Symptom:** a vector local reached only through inlines (`vDiff.Magnitude2D()`, `vDiff.MagnitudeSqr()`) is split
late, and its members take numbers C2 has freed. Which numbers they get depends on what else was made first. In
`CPedGeometryAnalyser::IsEntityBlockingTarget` (5f3970, #454), Android's `DotProduct(normals[s], pos)` makes a `$T` for
`normals[s]` that takes `$28`, and `vDiff.y` gets the free `$15`, below x's `$21`, so the commute sort sums x first. The
original sums y first. With the dot product written out, `normals$+4` takes the 15 and `vDiff.y` gets `$28`. With
`const CVector &n = normals[s]; DotProduct(n, pos)`, there's no `$T`, and `vDiff.y` gets `$30`.

**Try:** when a member's number in the `commute` lines looks reused (well below its neighbours), look for an inline's
argument temporary or a split member made before it. A by-reference argument, or a local naming the element, removes
the temporary. In `LiesInsideBoundingBox` (5f3880), every MagnitudeSqr form tried left x above y (x16 y12, x20 y15, x15
y11), against the written-out sum's early split (x7 y9 z11).
