# VC6: a value read once and kept across calls is an inlined helper's parameter

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: calls

**Symptom:** a RenderWare draft whose flow is the original's but where the original reads a member once and keeps it,
in a register or a slot of its own, across several calls (`pq->root` loaded once and pushed from `[esp+2ch]` for four
`FindBestCut` calls, where the draft reloads `[pq+4000h]` before each), or starts a loop with a fresh copy of a
pointer the draft walks directly (DXT1's texel pointer loaded into `eax` from its slot right before the three-colour
loop, as the inlined `DecodeColorBlock` does before the four-colour one). Hundreds of lines differ, as the copies
change every priority after them; register masking doesn't make them go away.

**Try:** put that part in a `static __inline` helper with the value as a parameter: VC6 copies an inlined callee's
arguments into ranges of their own (`$T` temporaries), so a member read for the call is read once, and a pointer
passed is a new variable. `RwPalQuantResolvePalette` (80af60) went from 233 lines off to 27 with the four cuts and the
dir search in an `nCut(root, whole, set1, set2)` and each `InitLeaf` + `addvolume` in an `nVol(volume, root, cube)`
(Android's palquant has helpers by those names for the same jobs), and matched after two more changes. The order of
the helper's parameters counted: of the 24 orders of `nCut`'s four, only those with `whole` ahead of `set1` gave the
original's registers (10 lines off against 18). `_rwD3D9DecompressDXT1` (81e720) went from 161 to 31 with its colours
in a DXT1 copy of `GetColorBlockColors` that returns whether the block has four colours (VC6 threads the returned
constant, so the original's single compare stays), the four-colour blocks through the inlined `DecodeColorBlock`, and
the three-colour loop walking a copy of the texel pointer. A helper returning a flag, where the draft had a second
`if` on the same compare, removed the second compare.
