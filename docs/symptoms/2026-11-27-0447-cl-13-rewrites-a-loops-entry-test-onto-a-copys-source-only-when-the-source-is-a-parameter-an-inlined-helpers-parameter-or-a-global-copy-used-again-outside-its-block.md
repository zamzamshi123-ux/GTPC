# cl 13 rewrites a loop's entry test onto a copy's source only when the source is a parameter, an inlined helper's parameter, or a global's copy used again outside its block

Family: locals

**Symptom:** a cl 13 walk `t = SRC; while (t->parent != t) t = t->parent;` comes out copy first (`mov t, src` and then
the test through t), where the original tests through the source's register ahead of the copy (`mov ecx, [src]; cmp
ecx, src; mov t, src`) and keeps the parent for the loop's first step. rwD3D9RasterCopyQuad's target walk (4caae0,
#2892, main's d3d9raster.c:1002-1023) is the case: main gets the original's shape only with the tagged guard and
repeated store.

**Try:** know which sources cl 13 rewrites the rotated guard onto. rgx (round 8, 2026-11-27, no PR; zsrv's scratch
`fm/rgx`: rgc's kit retargeted, plus `kit/pk.py <log> [fn]`, which prints each colour pass's picks as id, name,
priority and order to register or drop; toys `t/t3-t5.c`) measured it on toys. It gives the guard-before-copy shape
when SRC is:

- a parameter, or a local that isn't itself a fold candidate (rgc's rule);
- an inlined helper's parameter;
- **a local copy of a global with a later use outside its own block**: `u = G; t = u; W(t); use(t, u)` gives `mov
  edx, [G]; mov ecx, [edx]; cmp ecx, edx; mov eax, edx`. This refines rgc's rule that a local copy of a global is
  propagated away
  ([11-27-0130](2026-11-27-0130-cl-13-charges-a-read-to-the-variable-it-names-after-copy-propagation-so-reading-a-global-instead-of-its-fresh-local-copy-lowers-the-locals-colour-priority-with-the-same-code.md)):
  that holds only when every use of the copy is in its own block. A use in a second block keeps the copy past the
  early fold.

It gives the plain copy-first shape when SRC is a global, a member of a global struct, `*pointerGlobal`, an array
element, `c ? G : G2`, `G + 0`, `&*G`, `(T *)(void *)G` or `(n, G)`. `const` and `register` on the local change
nothing. A later use after a kill (a call) keeps the local in its own callee-saved or spilled range, so the global
isn't reloaded.

**For #2892** this means the original needs a name for the global's value that survives the early fold (a second
block or a later use) and is still folded into the global before colouring. The original reloads
`_RwD3D9CurrentRasterTarget` twice after the surface calls, which rules out a later use there, and between the walk
and the first call it reads only through dstTopRaster. Main's form gets the survival from its `if` guard plus the
arm's store. rgx's new forms, in normalised listing lines against 1.0 (plain 25):

| form | lines |
|-|-|
| `while ((parent = dst->parent) != dst) dst = parent;` | 26 |
| guard on targetRaster, then `dst = targetRaster->parent;` and the plain while | 102 |
| `if ((dst = G)->parent != dst) do ... while`, or with a while | 25 |
| `if (tR->parent == tR) dst = tR; else { dst = tR; while ... }` | 69 |
| walk a block-local copy, store dst in the loop | 114 |
| `RwRaster *const targetRaster = G; dst = targetRaster; while ...`, or `register` | 25 |
| `targetRaster = G; dst = targetRaster;`, plain while, dstRect reading targetRaster->nOffsetX/Y | 141 |

The last has the right guard, but targetRaster outlives the surface calls, is spilled, and the two reloads are gone.
Re-measured on 8b21ece6a, all 22 of rgc's forms give their old counts. In the pick log of `dst = G; if (G->parent !=
G) do ... while`, the walk is wrong (`cmp [ebx], ebx`, the parent reloaded in the arm) and G's range is 27, as its
block has n=2 without the parent CSE (the head form has n=3, which gives G +18 there instead of +12). G needs at least
32 to win the tie with tv331 on order (91 against 75), plus that CSE. #2892 stays open, and it is the only open cl 13
tag whose mechanism is colouring (rgx's sweep is in the journal's
[round 8b-9 entry](../journal/2026-11-27-0501-doc61-rounds-8b-9-proofs-the-fakematch-mechanisms-compile-order-inlining-and-wanteds-run.md)).
