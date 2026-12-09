# An index variable stepped per vertex gives the same memory edges as a pointer set again

Family: order

**Symptom:** the one in [11-16-1147](2026-11-16-1147-a-pointer-set-again-per-group-gives-the-groups-memory-edges.md). A
run of stores through one pointer at constant offsets, where cl's scheduler interleaves the groups that the original
keeps in statement order.

**Try:** besides setting the pointer again before each group (`pv = &maVertices[1];`), an index local stepped between the
groups also gives the edges: `Int32 n = 0;`, then `&maVertices[n]` in each macro and `n++;` after each vertex. cl folds
`n` to a constant, so the code has no `add` (unlike `pv++`, which adds an `add eax, 1Ch`), but the stores still get
edges between the groups, as they do through two definitions of a pointer. Checked with try-func (#2826):

- `CSprite::Set4Vertices2D` 70e1c0 and 70e2d0: the index form **matches**. `&maVertices[1]`...`[3]` written as constants
  doesn't help (196 bytes off), so the edges come from the variable, not from the address.
- `sub_710d50` 710d50: `RwIm3DVertex *pVertices = sub_70F930(n); Int32 k = 0;` with `&pVertices[k]` and `k++;`
  **matches** in either block on its own, with the other block keeping `pBase`/`pVertices = &pBase[k];`. In both blocks
  at once, every store matches but the three reloads after the quad loop come out as `esi, ecx, edi` where the original
  has `ecx, edi, esi` (6 bytes off). Declaring `k` with `i` and `q`, before `numQuads` or at the top of the block, and
  `&pVertices[k++]` in the colour macro, all stay 6 bytes off. That's probably a range id (see
  [11-13-1338](2026-11-13-1338-two-reloads-at-a-loops-latch-the-other-way-round-are-the-loop-pointers-first-read-ahead-of-the-null-initialisers.md)).

This doesn't remove #2826's tags. The index is as invented as the reassignment: Android's text and the DWARF have one
`pv` stepped with `pv++` and no index local. Use it when a function with no Android text needs the edges and the
reassignment doesn't fit.

**Didn't give the edges** (70e1c0, all 196 bytes off unless noted): stepping the parameter (`maVertices++`, no `pv`);
Android's non-`const` `fScreenZ`/`fRecipCameraZ` with `pv++`; `++pv` in each vertex's first macro; a `static inline`
per-vertex setter called with `pv++` (248). For 710d50, a `for (k = 0; k < 6; k++)` loop over `CVector v[6]` with
`RwIm3DVertex *pv = &pVertices[k];` in the body: cl unrolls it, but the colour stores still sink to the end and the
array packs the six frame copies together, where the original scatters them (800 bytes off).
