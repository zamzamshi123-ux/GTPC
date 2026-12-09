# 2026-11-15: #454's two PedGeometryAnalyser ties measured, no shared inline found (n454)

**Goal:** find the shared header inline whose original shape adds the missing node to 5f3880 LiesInsideBoundingBox
and 5f3970 IsEntityBlockingTarget, which are 4 bytes off each in Android's text after #2562.

**What decides it:** the loop DotProduct's y product is `mul [tvL+0] [tvP+0]`: tvL is the walking pointer into
normals, and tvP is `pos + 4`, CSE'd from the first statement (FromSubtract / operator-). In 5f3880 these are tv431
and tv267, and in 5f3970 tv466 and tv302. Both pairs are 164 apart, so both tie at the same rank and the normal
loads first. For the original's order, 5f3880 needs the gap to be anything other than 0 mod 4, and 5f3970 needs it to
be 2 or 3 mod 4. boundr's "one early node" holds only for 5f3880: one float bracket outside the loop moves tv466 to 467
(rank c008), which still loses. Brackets round the DotProduct call (+3) and the split `f` happen to give a 2 or 3.
Measurements are in the symptom file of the same time. The pool kit (ida/pool) shows the kind-15 temps in one
contiguous run of pools in both functions, so there's no pool-boundary effect.

**Shared inlines checked (none explains both):**
- GetPosition: the else, ternary and if/return forms all give the same temps. CMatrix::GetTranslate fits libGTASA's
  Matrix.h:95:47 as written.
- The GetBoundRadius chain: the DWARF matches ours level for level. Brackets in CEntity::GetBoundRadius,
  CBaseModelInfo::GetBoundingBox or GetModelInfo give 0. In CBoundingBox::GetBoundRadius they give +1 in both, which
  fixes 5f3880 only and flips about 100 matched functions under try-func --all.
- ComputeEntityBoundingBoxPlanes chain: the wrappers' rows (Corners 321:3 tail call, Planes call at 541 with its
  epilogue at 542:3, SegmentPlanes 643:3) fit `if (!ms_bUseEntityBoundsCaching) { ...Uncached...(...); return; }`
  with a dead cached path that no source records. Every wrapper shape, including dead float code after the `if`,
  gives 0. ComputeEntityBoundingBoxCornersUncached's draft body made visible (/DNONMATCHING) gives 0.
- DotProduct: its rows fit the bracketed friend (argument order confirmed by the v1/v2 load columns in both).
  Unbracketed, the temps come out right (-3/-1), but other sums move (10 bytes each).
- MagnitudeSqr (5f3880 only): unbracketed it gives -1 and 5f3880 matches, but #2473's rows (178:11/14/17/20) need the
  bracket.
- CMaths::Sqrt/Abs (5f3970 only): `sqrt(f)`/`fabs(f)` give -1 and 5f3970 matches, but CMaths::Sqrt/Abs have no
  inlined libc++ overload in the DWARF, while other units' copies do, so the original calls sqrtf/fabsf as ours does.

**Line-table findings (r15c, helpers/clangcol/cc.py; neutral in cl 13, so not applied):**
- 5f3970 line 2184 sums the bound radius product FIRST: rows 53 (`*`), 80 (`+`), 88 (`*`). A candidate
  `pEntity->GetBoundRadius()*pEntity->GetBoundRadius() + radius*radius` gives 52/79/87, so it is one character short
  somewhere before column 52. Android has `radius * radius + ...`.
- 5f3970 line 2200 is `if(dot + obscVal > 0.0f)` (row 10; Android's `obscVal + dot` gives 14).
- 5f3880 declares `i` before the loop (the DWARF has i in the if-block next to normals/ds, and f in a nested block):
  `int i;` at 2157, `for(i = 0; ...)` at 2158.
- 5f3970's empty lines fit braced `{ return false; }` arms (2178-2180, 2185-2187, 2201-2203; end at 2206).
None of these move the temps. The FAKEMATCH (#454) forms stay.

**Next:** the missing late temps sit between each function's first statement and its loop. Either something in that
stretch differs in both by 2 or 3 mod 4, or 5f3880 and 5f3970 each differ separately (5f3880 by 1-3, 5f3970 by 2-3).
A hook that numbers the kind-15 temps by IL node, so each run of temps can be attributed to a statement, would show
which.
