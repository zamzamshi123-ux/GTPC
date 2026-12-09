# palquant.c's median cut

## Done

- The rest of palquant.c that was plain asm (#380), written from the asm with the SDK object's names (from the symbol
  table of rwcore.lib's palquant.obj): `StatsAdd` (`80b910`) and `FindBestCut` (`80ba30`) match; `assignindex`
  (`80b5d0`), `addvolume` (`80b730`), `CalcNodeWeights` (`80bca0`), `RwPalQuantResolvePalette` (`80af60`) and
  `RwPalQuantMatchImage` (`80bf20`, from Android's) are drafts. `RepresentativeColor` (`80b490`) and `GetIndex`
  (`80c430`) were written already and are now recorded as drafts.
- The helpers are external, as `AllocateToLeaf` is (FAKEMATCH #1649), and `FindBestCut` matches only with
  `addvolume`'s draft compiled in the file, which is why that draft is outside `NONMATCHING` (#1649 again, as
  `ExtractNodes`' dependence on `RepresentativeColor`).

## Learned

- `FindBestCut`'s "whole minus left" is an inlined helper the SDK object has no symbol for; written as a static that
  takes pointers, cl orders its products as the original (symptoms file).
- `assignindex` came within 20 bytes once the node's corners were a local box with `origin` copied first: what's left
  is the sunk pushes of 2026-11-11-1048 and one `lea`'s operand order.
- `CalcNodeWeights` keeps a NULL result in a local set at the top (`xor eax, eax` on entry); what's left is the same
  `fld [leaf] / fadd st(n)` adds that keep `LeafAddPixel` a draft.

## Next

- `RwPalQuantResolvePalette` reloads `QuantDepth` after every call, like the 9044 compiler's other file statics; an
  `extern` `QuantDepth` (as #967 did elsewhere) might get its loads, but it would change every function of the file.
