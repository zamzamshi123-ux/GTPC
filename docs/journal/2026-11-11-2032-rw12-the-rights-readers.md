# rw12: the four rights readers go from 23 bytes to 2

The pointer-or-NULL lever (2026-11-11-2007, in #1816) applied to RenderWare drafts whose diffs have a `neg` / `sbb`
that the original doesn't. A scan of every RenderWare draft's diff found few: the d3d9convrt.c alpha tests, `D3D9System`,
`_rwD3D9ImageFindFormat`, `SortVertsByMaterialCB` (cl's own `sbb` for the `-1`), and the StreamWrite functions, whose
last `return NULL` cl makes branchless.

## Changed, still drafts

- `_rpReadAtomicRights` (`749120`, baclump.c), `_rpReadMaterialRights` (`74d7d0`, bamateri.c), `_rpReadWorldRights`
  (`761d60`) and `_rpReadSectRights` (`761e00`, babinwor.c), 23 bytes each, now 2: with the second test's
  `return NULL` written as `s = NULL`, cl gives the first `return NULL` its own `pop esi / ret` in line, as the original
  does. What's left is the second: cl clears esi and falls into the `return s`, where the original has another
  `pop esi / ret`. Both tests as `s = NULL` with an `else if`, the second joined into one condition with `&&` (still 2),
  the second as `if (ok) return s; return NULL;`, a return of `s` inside the arm and a `?:` didn't get it.

## Tried, left

- `RpMaterialStreamWrite` (`74e050`): its last `return NULL` as `material = NULL` is further off (129 bytes, and the
  size changes), as its four other returns still share cl's one epilogue.
