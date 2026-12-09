# cl 13 charges a read to the variable it names, after copy propagation, so reading a global instead of its fresh local copy lowers the local's colour priority with the same code

Family: locals

**Symptom:** a cl 13 function has the original's instructions with two callee-saved registers swapped, because a
local loaded from a global has a colour priority a few points too high. The plain forms move nothing, and the match
needs a `volatile`, a repeated store or some other probe. D3D9RasterClearGeneric (4caea0, #2726) needed a volatile
read of `pixels` at the unlock
([11-25-1543](2026-11-25-1543-a-volatile-read-at-a-call-can-buy-a-register-permutation-by-taking-a-long-ranges-reference-out-of-a-block-which-lowers-another-ranges-priority.md)).

**Try:** write each read through the symbol whose range should pay for it. rgc (#4210, 2026-11-26, which closed
#2726) re-measured the priority pass with block hooks in a logging C2.DLL (kit in zsrv's scratch `fm/rgc/kit`:
`hp.py` adds the hooks, `bk.py` prints each block's share of a range's priority, `vr.py` runs variants). Its chk.py
recomputed all 580 first-pass priorities of d3d9raster.c from the block lines.

- **The formula** ([11-14-1113](2026-11-14-1113-a-register-priority-is-block-weight-times-ranges-in-the-block-times-cost.md),
  confirmed): a range's priority is the sum over blocks of `w * n * cost` where it is referenced, less `w * n` where
  it is only live through. `w` is 1 shifted left by the loop depth. `n` counts the class's ranges *referenced* in that
  block, not those live in it. `cost` is 2 per definition or use of a variable, so `raster = G; raster->depth` costs
  4. Ties go to the later last reference, then to the higher number.
- **A read is charged to the variable it names** when the ranges are built. `r = G; if (G->depth == 32)` and
  `if (r->depth == 32)` give the same code, as G's value is already in r's register, but the first charges the read
  to G's range and the second to r's (toy t2: r 22 to 18). One moved use is `2 * w * n` points.
- **Copy propagation runs first, and decides the name.** A copy from a parameter or a local is propagated into the
  rotated guard of a loop that walks the copy (`t = r; while (t->parent != t) t = t->parent;` charges the guard to
  r). A copy from a global isn't (the guard is charged to t). A local copy of a global is itself propagated away
  (`l = G; t = l;` leaves no l range), so a named copy can't stand in for a parameter. A global read twice with
  nothing between is shared, and only a kill (a call or a store through a pointer) between the copy and the local's
  later uses keeps the local.
- **volatile and taken addresses** act only through the live ranges they split. A volatile read isn't a reference
  of the variable's range: `pixels` went from one range (lock to unlock, priority -159) to three row pieces (8 each).
  Declaration order and first use don't move priorities.

D3D9RasterClearGeneric now reads the depth through the global in its three tests (main's d3d9raster.c:1309-1354):

```c
raster = _RwD3D9CurrentRasterTarget;
/* ... */
if (_RwD3D9CurrentRasterTarget->depth == 32)
```

raster's priority goes from 41 to 33, below the 8-bit row counter's 36, so the counter takes edi and raster ebp, as
in 1.0. All three tests are needed: through raster in all three is 353 bytes off; only the 32 test changed, 125; 16 only,
349; 8 only, 358; 32 and 16, 13; 32 and 8, 48; 16 and 8, 125 (aud89's try-func runs). The volatile went.

The audit (aud89) passed it as readable: every other read of the target in that case goes through the global
(cType, parent, cFormat, nOffsetX/Y, the lock's argument), as do the camera cases' own `->depth != 32` tests
(main's d3d9raster.c:1234 and :1438). raster passes the readable-local test (used for the strides, the 8-bit walk and the
unlock, names the locked target, and carries every fill). It's the weakest of the precedents (#4178's inNormal,
#4183's h), as the tests come right after the assignment, and the comment says the asymmetry is forced.

**Where it doesn't reach:** rwD3D9RasterCopyQuad (4caae0, #2892, main's d3d9raster.c:1002-1024) needs the global's
value under a local name that copy propagation keeps for the walk's guard and first step and still folds into the
global. Only an inlined helper's parameter does that, and cl 13 writes every inline a unit calls out, while the
original has no copy of one. rgc measured the alternatives in normalised listing lines against 1.0 (plain is 25): the
walk as a `do` inside the arm 0 (the same two stores, so the same tag), `dst = G; if (G->parent != G) { dst = G; do
... }` 67 (the arm reloads G: fetches in different blocks aren't shared), no arm store 24, the store in an else arm 70,
`dst = targetRaster` ahead of the guard 25. #2892 stays open.

**Lead:** on other cl 13 register-permutation tags, where a local copied from a global looks too high, read the
global directly at the uses ahead of the first kill.

**Update (rgx, 2026-11-27):** a local copy of a global is propagated away only when every use of it is in its own
block. One used again outside its block survives the early fold, and cl 13 then rewrites a walk's entry test onto it,
as it does for a parameter: see
[11-27-0447](2026-11-27-0447-cl-13-rewrites-a-loops-entry-test-onto-a-copys-source-only-when-the-source-is-a-parameter-an-inlined-helpers-parameter-or-a-global-copy-used-again-outside-its-block.md).
