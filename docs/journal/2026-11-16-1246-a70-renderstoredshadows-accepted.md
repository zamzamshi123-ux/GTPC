# 2026-11-16: RenderStoredShadows accepted with its two parts tagged (a70, FAKEMATCH #2834)

**Done:** `CShadows::RenderStoredShadows` (70a960) matches and is accepted. It's out of `#ifdef NONMATCHING`. The two
invented parts s70 found (#2831, docs/journal/2026-11-16-1229-s70-renderstoredshadows-requirements.md) went in as
recorded, and nothing else changed:

- `static inline float H(float v) { return v * 0.5f; }`, with `U = H(DotProduct(...) * (1.0f / SideSqr) + 1.0f)` in
  all four `WATER_SHADOW_VERTEX` corners;
- MaxDeltaX and MaxDeltaY declared once at function scope and assigned in the RenderShadowNum block and the water pass.

Both are tagged under #2834. The scope move contradicts libGTASA's DWARF, which declares both locals inside the
RenderShadowNum block (lines 1659/1660). It was chosen over the other form s70 found, dropping Android's
`CColPoint TestColPoint;` (DWARF line 1573, function scope), because it keeps every local the DWARF lists and only moves
where two of them are declared. This follows the coordinator's corrected rule: Almamu's practice (#2597's `||` split,
tagged under #2598) accepts a form that contradicts the rows or the DWARF when the tag says so, and the smaller
contradiction is preferred.

**Learned:** nothing new about the compiler. s70's report was exact: try-func said `matches` on the first build with both
parts in place, and the whole of Shadows.cpp still matches.

**Next:** #2834's "To close this": a backed form of `(x + 1.0f) * 0.5f` with no `#615`, and a -2 locals-class shift the
DWARF allows. The water pass is PC-only and has no libGTASA rows, so its forms can't be checked against columns.
