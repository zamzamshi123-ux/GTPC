# _rxD3D9VideoMemoryRasterListRestore

## Done

- `_rxD3D9VideoMemoryRasterListRestore` (4cc970, #93) is a draft in d3d9raster.c: cfg2's body, committed now its
  relabel (#1787) has merged.

## Learned

- Reading `next` ahead of `raster` at the loop's head puts the parent test and the store of `next` in the original's
  order; only the ecx/edx pair is still swapped.
- A format local ahead of the switch is widened with `xor edx, edx; mov dh, cFormat`, as the original widens it, but
  once, before the parent test, where the original does it in each case. A local in each case folds back to a byte test.

## Left

- The two spots in the draft's comment. It's in config/rewritten.csv, and config/steam.csv doesn't map it.
