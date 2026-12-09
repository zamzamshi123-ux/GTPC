# palquant's helpers, LeafAddPixel and RwPalQuantAddImage

## Done

- `AllocateToLeaf` (80aed0), `CountLeafs` (80be60) and `ExtractNodes` (80beb0) match (#380). All three are static in the
  SDK's palquant.obj. Here they're external, which is FAKEMATCH #1649. `ExtractNodes` was a draft only because cl had
  `RepresentativeColor`'s body in the same file. With that draft left out of the matching build, cl can't see which
  registers the callee uses and saves ebx as the original does (the row at line 774 of docs/decompiling.md).
- Two drafts, worked out from the asm, as Android's palquant is an older algorithm:
  - `LeafAddPixel` (80ad90): the SDK's `RwRGBARealFromRwRGBA`, `RwRGBARealScale` and `RwRGBARealAdd` macros give the
    original's code except the last adds (28 bytes). Its two weights are 0.50936967 and 0.19420783, whose reciprocals are
    `RepresentativeColor`'s.
  - `RwPalQuantAddImage` (80aa80): `AllocateToLeaf`'s first level inlined, as in the original. The shift and the channel
    load order give different registers.

## Learned

- The pixel's low bits, `(1 << (8 - QuantDepth)) - 1`, are what `LeafAddPixel` accumulates, not the whole channel.

## Left

- In #380: `RwPalQuantResolvePalette`, `RepresentativeColor` (draft), `assignindex`, `addvolume`, `StatsAdd`,
  `FindBestCut`, `CalcNodeWeights`, `RwPalQuantMatchImage` and `GetIndex` (draft, the original's tail call through
  its argument slots).
