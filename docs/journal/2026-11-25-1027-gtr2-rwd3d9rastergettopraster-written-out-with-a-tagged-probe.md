# 2026-11-25: rwD3D9RasterGetTopRaster written out, with a probe tagged #2892 (gtr2)

**Done:** d3d9raster.c's `rwD3D9RasterGetTopRaster` helper is gone. It was the last inline copy LINK 7.0 kept that
the original doesn't have (4cd360). rwD3D9RasterCopyQuad (4caae0) walks both rasters in the function: the source's as
a plain `while` (cpy4), and the target's with a probe under the maintainer's one-off exception (2026-11-24). The probe
is a named copy of the global for a guard that repeats the loop's test, and dstTopRaster stored again inside it,
tagged `FAKEMATCH (#2892)`. The bytes are the same.

## Learned

- **Why written-out walks missed.** The helper's IL is the guard `G->parent != G`, then
  `do { t = t->parent; } while (t->parent != t)` with the guard's load carried into the loop. A named loop variable
  set from the global never gets the guard read through the global's register. Either the guard reads through the
  variable after the copy (578 bytes), or the loop gets its own pre-header load (`mov ecx, [ebp]`, 574).
- **A copy of a local is propagated, a load of the global isn't.** With `targetRaster = G`, a guard on `targetRaster`
  reads through the global's register (they're coalesced). `dstTopRaster = targetRaster` in the arm is then propagated
  into the loop's first `dstTopRaster->parent`, so that is the guard's expression and needs no load. Written before
  the guard, that copy makes dstTopRaster the guard's name instead (578).
- **The priority comes from the block.** With the store only in an `else` arm (s1, s3, s4) the walk is right but
  dstTopRaster is 34/30 and loses to the srcRect temporaries (34, higher order): 480 to 497 bytes. Stored in the
  guard's arm, with `dstTopRaster = G` ahead for the other path, it's 36/30 and the global's range is 33/8, the
  helper's. The colour log is the helper's node for node.
- **Close but wrong:** `dstTopRaster = parent; do { dstTopRaster = dstTopRaster->parent; } while ...` (k sweep) is
  1 byte off with the helper's colouring, but it steps twice before testing.
- Other forms, about 230 (scratch copy through tools/logging-cl.py):
  - guard on the global with the copy at the join (i1: the global 33/8, the variable split);
  - a peeled first step, `while` or `do` after it (i5, j1, j2: right colours, a second copy of the step, 457 bytes);
  - `goto` into the loop's test;
  - assignments in the condition, `(dst = G)->parent` and comma forms (578);
  - a named copy ahead of the variable (578), and block-local walks with a copy after (578);
  - re-reading `dst->parent` inside the guard (547 to 574);
  - the 144 combinations of gen_k.py: init, guard, first step and inner loop.

  Kit in ~/.cache/gtasa-maintainer/gtr2/.

## Measured

`link7.py --emulate-order --compare`: the 4cd360 +0x10 shift is gone, and `.text` has 0x42afd9 of 0x42afd9 bytes in
place. With `--emulate-copies` the output is the same as without it: `.text` 0x14 bytes differ (first at 53d591),
`.rdata` 0x1, and the CHeli `.bss` pair. origin/main's d3d9raster.c with `--emulate-copies` gives the same, so none of
that comes from this change.

## Next

- #2892 stays open for the probe: whatever source the original had (no SDK macro, no helper) is still unknown.
  docs/symptoms/2026-11-25-1027 has the technique.
