# VC6 leaves no copy of a static it expands at every call, and cl 13 always leaves one

Family: calls

**Symptom:** a helper written as a plain `static` (or `static __inline`) function is expanded at every call, and the
question is whether the original had it as a function at all. #4188 accepted #2167's four cache-clearing statics in
d3d9rendst.c as readable (main's d3d9rendst.c:448), and the same form was proposed for #2462 and #2892.

**Try:** look for an out-of-line copy, knowing which compiler built the unit (ana).

- **VC6 (the RenderWare SDK objects)** leaves no copy of a static it expands at every call. Our VC6 d3d9rendst.obj has
  no symbol for any of the four `D3D9ClearCache*` statics, so the original having no copy says nothing against them.
- **cl 13 (game code)** writes out every inline it calls, even when every call is expanded
  ([11-23-0537](2026-11-23-0537-cl-writes-out-every-inline-a-unit-calls-so-one-the-original-has-no-copy-of-was-never-called.md),
  lnk5, cp6). So in a cl 13 unit, a helper the original's `.text` has no copy of wasn't a function there. #2892's
  rwD3D9RasterCopyQuad (4caae0) is cl 13 code: it lives in src/Game/RwStuff/d3d9raster.c, built with the game. A plain
  `static RwRaster *rwD3D9RasterGetTopRaster`, its pre-#4119 form, gives the same function bytes, but the original has
  no parent-walk copy (4cd360 shifts under `link7.py --emulate-order`). Its tag also steers register colouring (a `$T`
  priority), not the inliner's budget, so #4188's precedent doesn't reach it.
- **A helper that fits VC6's budget only by bypassing it isn't #2167's case.** #2462's `rwD3D9SetRenderStateInline`
  (7fe420, main's d3d9rendst.c:1474-1475) is `static __forceinline`. Inside the fog type setter, calls get only 178/23
  of VC6's budget, so any callee over 40 nodes is refused (the smallest split is 47/48 nodes), and a plain `static` or
  `static __inline` helper is 872 bytes off (0x5fc against 0x650). #2167's statics fit by being charged against the
  budget, and this one fits only by bypassing it, the case the 2026-11-20 `__forceinline` ruling covers.

ana posted both comparisons, asking the maintainer whether #4188 reaches them (#2462 and #2892). Nothing changed.
