# 2026-11-12: native.c's streaming drafts under VC6 (rw18)

**Done**
- `_rpGeometryNativeWrite` (7637f0), `_rpWorldSectorNativeWrite` (763f20) and `_rpWorldSectorNativeRead` (7641c0)
  match. All four `#440` do/whiles of native.c are `for` loops again, as nrw2 found on #348, which closes #440: with them
  the writes' "product order" difference is gone. The reads take nrw3's index-read form (#348) and leave the vertex
  stream loop with `failed = TRUE; break;` where they returned.

**Learned**
- docs/symptoms/2026-11-12-0029-vc6-shares-a-loops-failure-with-the-flag-test-after-it-through-a-break.md: VC6 only
  gives the loop's failure and the flag test after it one cleanup block when the loop breaks out to the test.

**Left**
- `_rpGeometryNativeRead` (763a80), 12 bytes: `version` and `numElements`, and `vertices` and `n`, have each other's
  slots. Declaration order, scope (function, block or loop), the lock written with a ternary for its flags, and the
  file's symbol numbers (extra declarations ahead of it) didn't move them; the sector's read, written the same way
  but without the morph-target branch, matches.
