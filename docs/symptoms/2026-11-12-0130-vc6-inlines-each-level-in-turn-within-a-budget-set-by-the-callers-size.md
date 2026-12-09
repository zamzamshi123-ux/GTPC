# VC6 inlines one level at a time, within a budget set by the caller's size

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: calls

**Symptom:** under VC6 `/O2 /G5 /Ob2` a helper is inlined at some of its call sites in a function and called at
others, and padding the helper flips every site at once. Seen in `D3D9System` (d3d9device.c, 7f5f70), whose original
inlines `D3D9CalculateMaxMultisamplingLevels` for `rwDEVICESYSTEMUSEMODE` and `rwDEVICESYSTEMSETSUBSYSTEM` but calls it
for `rwDEVICESYSTEMOPEN`, which comes between them, and in `_rwD3D9RasterSetFromImage` (d3d9convrt.c), whose
original calls `D3D9SelectConvertFn` twice though it is small.

**What VC6 does** (measured on small generated files, `tools/vc7.py` with `deps/vc6`):
- Each function has an inlining budget, and its size grows with the caller's own code, wherever that code is. 40
  call sites of a 10-statement static in an otherwise empty `switch` got 13 inlined; 100 got 28; 300 more statements
  in the last case got all 40 inlined.
- The calls in the caller's own body come first, in source order (which is also the order the cases are laid out
  in). The first sites are inlined until the budget runs out, and later sites the helper doesn't fit stay calls. A
  smaller helper later on can still fit.
- The calls that the first level's inlined bodies bring in come after all of the caller's own calls, and **in reverse
  source order**: 40 single-call wrappers, each calling the same static, were all inlined, and the static was then
  inlined only into the last 13.

So a call the original leaves out of line between two inlined copies of the same callee is a call inside an inlined
helper. It's a second-level call, looked at once the first level has used up the budget. In `_rwD3D9RasterSetFromImage`
the two `D3D9SelectConvertFn` calls sit in the inlined 16-bit helper
([2026-11-12-0119](../decompiling.md#calls-and-inlining-calls)). In
`D3D9System`, `rwDEVICESYSTEMOPEN` and `rwDEVICESYSTEMSTART` (whose `D3D9ClearCacheShaders` and `D3D9ClearCacheMatrix`
the original calls, while it inlines the smaller `D3D9ClearCacheLights` after them) look like inlined helpers. The
SDK's object has `D3D9DeviceSystemStop` and `D3D9DeviceSystemStandards` out of line, which would fit that pattern. With
only `OPEN` and `START` (and `CLOSE`) moved into helpers, our draft still had enough budget to inline everything, so
the original's `D3D9System` has more of its code in helpers, or less of it, than the draft. Not found yet.

**Try:** count which sites the original inlines and in what order. A site that breaks the source-order pattern is
nested in another inlined function. To spend less budget, move code the original had inlined into helpers. To have
more, write code into the caller.
