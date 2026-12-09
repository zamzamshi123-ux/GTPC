# 2026-11-24: no code-free probe raises the target walk's global (gtr)

**Done:** nothing in src/. #2892 under the maintainer's one-off exception (2026-11-24): trade d3d9raster.c's
`rwD3D9RasterGetTopRaster` helper for a FAKEMATCH probe in a written-out walk. No probe that adds no instructions was
found, so the helper and its tag stay, and `link7.py --emulate-order` still shifts 4cd360 by +0x10.

## Learned

Base: both walks written out, the target with a `parent` local (cp6's best, 101 bytes in rwD3D9RasterCopyQuad, 4caae0).
`_RwD3D9CurrentRasterTarget`'s range is weight 4, prio 23; the original's needs 8 and 33 or more (cp6,
docs/symptoms/2026-11-24-1032). Only references that last until register colouring count. Every one of these is removed
earlier and leaves weight 4 and 101 bytes:

- reads into an unused local or array, `(void)` reads, a self-assignment of the global, `x ? G : G` and `(G, G)`;
- no-effect comparisons (`if (G != dstTopRaster) { }`, `if (G == G) { }`), and comparisons whose two arms are the same;
- `__assume` on the global (`!= NULL`, `== dstTopRaster`, on its parent) and `if (...) __assume(0)`;
- a second `dstTopRaster = G` before or after the parent read, chained assignments (`dstTopRaster = parent = G`), `*&G`;
- a redundant first test naming the global and the loop variable (`parent != G && parent != dstTopRaster` and its
  orders): value numbering knows the variable is still the global and folds it before weights are taken.

What does reach colouring is a store: the global stored into `dstSurface`, `srcRect.left` or a scratch global (cp6's pr2)
lifts the weight (6 per store; two give 8, prio 35, and srcTopRaster's piece takes ecx), but the store stays in the code.
So a probe that keeps the original's bytes has to be a reference that lives to colouring and is then dropped, and C gives
none: the helper's `$T` is the only source of one found (its copy is substituted into the rotated guard after the
weights are counted).

Forms swept besides the probes (about 120, scratch copy through tools/logging-cl.py): the guard on the global with the
loop variable at block or function scope (504, the global gets w8/p35 but the variable falls to w26/p28 and is dropped
in round 1), every cross of three initialisations, six first tests and `do`/`while` (36: 99 to 575; the 99 is
`parent = G->parent; dstTopRaster = G; if (dstTopRaster->parent != dstTopRaster) do ...`, no closer), `register` on
dstTopRaster, a named copy of the global ahead of the variable, `for`/`while ((parent = ...) != ...)` walks, the target
read at function entry, and `RASTEREXTFROMRASTER(dstTopRaster)` written at each use in place of `topRasExt`.

## Next

- #2892 stays open with the helper. A code-free probe would need an IL reference that survives to colouring; none of the
  C forms above is one. What's left is the other side of the race: anything that ends colouring round 2 before the
  cube/face byte (tv331, prio 32) without touching the global. Scripts in ~/.cache/gtasa-maintainer/gtr/.
