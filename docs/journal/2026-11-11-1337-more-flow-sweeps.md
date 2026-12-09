# More sweeps of flow rewrites over the game drafts, none matching

Following [the first ones](2026-11-11-1316-flow-sweeps.md), each compiled every game draft outside the files others
hold with one rewrite at a time, in the drafts' build. None matched a draft that's free; they're written down so they
aren't run again.

## Learned

- A run of `if (c) return x;` tests as an `else if` chain, with an `else` before a `return` that follows (35 drafts),
  and a returned `a || b` or `a && b` as early returns and a last `return b;`: no match.
- An assignment made before an `if` that may overwrite it (`p = a; if (c) p = b;`) as an `if` / `else`, and the reverse,
  each also as a ternary (80 drafts, 322 variants): no match among the free drafts. The `if` / `else` form is what
  took `CInterestingEvents::ScanForNearbyEntities` (#1660) from 86 bytes to 29, so it's worth trying by hand where
  the original sets a register on one path only.
- Across the sweeps, rewrites that cl compiles the same way are the rule: an `else` after a return other than the
  first and a `while` for a `for` gave most drafts' bytes unchanged.
