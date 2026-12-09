# A volatile read at a call can buy a register permutation by taking a long range's reference out of a block, which lowers another range's priority

Family: locals

**Symptom:** a cl 13 function matches only with a volatile read of a local at one call, and without it the code is
the same instructions with the registers permuted: a constant zero held in a callee-saved register from the top
(`xor ebx, ebx; cmp eax, ebx`, `push ebx`), where the original tests with `test eax, eax`, pushes immediates and has
`xor edi, edi` later. D3D9RasterClearGeneric (4caea0, #2726, d3d9raster.c:1413): `_rwD3D9RasterUnlock((*(RwUInt8
*volatile *)&pixels), raster, rwRASTERLOCKWRITE);`, 353 bytes off plain.

**Try:** read the colour lines of both compiles, not the variable the volatile names. vcf (#4138, 2026-11-25; cl 13
logging compiles of the real file with `~/.cache/gtasa-pc/fm/vcf/h/lg13.sh`, logs in `fm/vcf/r/`) found:

- **With the volatile:** `pixels` is three small pieces, one per row loop (priority 8 each). raster has priority 32
  (order 404). The 8-bit row counter `y` (priority 35, order 427) is coloured first and takes `edi` from {edi, ebp};
  raster is left `ebp`. The late zero constant (weight 0) stays in memory, so the pool test is `test eax, eax`, the
  arguments are immediates, and result's FALSE is `xor edi, edi` before the lock: the exe.
- **Plain:** `pixels` is one range from the lock to the unlock (priority -159, weight 12), dropped and split four
  times. raster's priority rises to 41, because the unlock's block now references two class ranges. raster is coloured
  before the counter and takes `edi`, `y` gets `ebp`, and a zero piece (weight 1, preferring `ebx`) gets `ebx` from the
  case start.

So the volatile has nothing to do with `pixels`' memory. Each row's re-read of `pixels` is plain aliasing (its address
went to the lock, and the rows store through `RwUInt32 *`, `RwUInt16 *` and `RwUInt8 *` pointers;
[11-25-1407](2026-11-25-1407-d3d9rasterclear-generics-per-row-re-read-of-pixels-is-cl-13-aliasing-and-its-volatile-buys-the-register-for-zero.md)).
What it buys is that the unlock's read isn't a reference of `pixels`' long range, which takes about 9 points off
raster's priority (priority is the sum over referenced blocks of `w * N * cost`, less `w * N` per block the range is
live through) and puts raster below the counter.

A readable form needs raster's priority at or below the counter's (a tie goes to the counter, with the higher order):
about 6 points less for raster or more for the counter, with the same instructions. cl 13's log has no per-block walk
lines, so the 9 points can't be split by block from it. Every earlier form keeps the long range: casts, `void
*pixels`, `(void **)&pixels`, declaration orders, raster set before the lock, the global at the unlock (972 bytes),
result's FALSE moved (367, 643, 1415). The goto (#4089) and the unused-local pad (now the used channel locals) are
gone, and the volatile is the issue's last tagged part.

**Issues:** #2726 proved blocked, with the mechanism (the tag comment was wrong and #4138 rewrote it).

**Update (rgc, #4210, 2026-11-26):** the volatile is gone and #2726 is closed. The three depth tests read
`_RwD3D9CurrentRasterTarget->depth` instead of `raster->depth` (main's d3d9raster.c:1309-1354), which moves those reads'
cost from raster's range to the global's and takes raster from 41 to 33, below the counter's 36. The block hooks that
split the 9 points by block, and the copy-propagation rules behind it, are in
[11-27-0130](2026-11-27-0130-cl-13-charges-a-read-to-the-variable-it-names-after-copy-propagation-so-reading-a-global-instead-of-its-fresh-local-copy-lowers-the-locals-colour-priority-with-the-same-code.md).
"Proved blocked" above was right only for the forms tried then. The cite d3d9raster.c:1413 is out of date.
