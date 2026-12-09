# 2026-11-15: three drafts accepted with FAKEMATCH tags (tagacc)

**Done:** went through the closest game drafts (rank-drafts' order plus the ones whose comments recorded a near form)
looking for any exact cl 13 form, invented or not, to accept under the maintainer's tagging policy. Three now match:

- `sub_5d8590` (5d8590): the move test as `vecMove.Magnitude2DSqr() > 0.0f` (FAKEMATCH #2659). Through the inline,
  vecMove's fields are first read in the late pool, after DotProduct reads vecForward's, which is near3's requirement
  for the dot product's x term. PC only, and Steam's copy is changed code, so the both-arm fractions are tagged too.
- `MainWndProc` (747eb0): WM_CLOSE's `return 0` as a `goto` to a `return 0;` after the last DefWindowProcA
  (FAKEMATCH #2660). The empty case's tail merges into the latest `return 0` before it in the epilogue's jump list,
  so WM_CLOSE's has to come after every other one in source order. PC only, with no Steam copy.
- `CRenderer::ScanWorld` (554fe0): the gbCameraStill dot product as `(float)((x + z) + y)` (FAKEMATCH #2661). Steam
  goes against the term order: VC10 gives Steam's bytes from DotProduct's x, y, z. The cast puts back the inline's
  float store and reload, so VC10 then differs only in the term order, and that is why the cast was chosen.

Not reached: 4e2ee0 (3 bytes), 612f90 (3 bytes); the forms tried are in their comments. 45d060, 720640, 738b20 and
6e91d0 have no recorded near-exact form, and their comments already list the invented forms tried.

**Learned:**
- A sum written with a bracket round two of its terms, `(a + b) + c`, is evaluated subtree first, so it can give an
  order that symbol ranks can't. Here it gave z, x, y from `(x + z) + y`.
- In 4e2ee0, the bike clamp's `/ 1.0f` (or `* 1.0f`, `/ 1`) takes away the jump threading of the true edge in three
  LATER clamps on other variables, even though cl folds it away. Probes and spellings didn't restore it
  (docs/symptoms/2026-11-15-1636-*).

**Next:** 4e2ee0 needs the later clamps' true-edge threading back with the bike's division in place.
