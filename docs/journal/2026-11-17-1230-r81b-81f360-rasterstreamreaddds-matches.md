# 2026-11-17: r81b, RwD3D9RasterStreamReadDDS (81f360) matches (FAKEMATCH #3039)

**Done:** `RwD3D9RasterStreamReadDDS` is accepted. After #3023 it was 9 instructions off (3 masked), and now it is 0. The
NONMATCHING guard is gone. Changes:
- A source fix: the three cube-map mip tests read `_RwD3D9DeviceCaps.CubeTextureFilterCaps & (D3DPTFILTERCAPS_MIPFPOINT
  | D3DPTFILTERCAPS_MIPFLINEAR)`. The exe reads c9bf44, which is DeviceCaps (c9bf00) + 44h. The draft had
  `TextureCaps & (MIPCUBEMAP | CUBEMAP_POW2)` at +3Ch, the same mask, so only the address showed it: try-func's
  `--accept` wanted a `+ 8` alias.
- The RGB cube map's R8G8B8 arm is written out in full and ends in `goto join888;` (symptom
  2026-11-17-1230-vc6-an-explicit-goto-*). This replaces #3023's goto into the other arm's check.
- Skip path: levelWidth computed first (the exe's order). One `size` variable with a single `RwStreamSkip` after
  both arms (symptom *-one-call-after-two-arms-*). A copy `w` for the block sizes, numbered first by a dead
  initialiser (symptom *-a-dead-initialiser-*). #3012's label form for the `levelHeight == 0` test inside the
  `levelWidth == 0` arm, replacing #3023's copy of that test in both arms.
- Dropped, because they were no longer needed: #3023's `levels > 1` CreateTexture copies and its `readLevel` goto.
- Kept from #3023 and tagged: the DXT1 scan's label form, the RwRasterUnlock in both loops, the skip path's `ext`
  pointer, and src before dst in the 24-bit loop. All seven invented parts are in #3039.

**Learned:**
- Cross-jumping stops at an argument push. Which arm's copy survives depends on how the arms reach the join, and an
  explicit goto to the join flips it without moving the layout.
- `commute` sorts by symbol number × 32 (first IL reference). A dead `= 0` initialiser renumbers a variable for free.
  Copies coalesce, so the colouring only moves when the copy is redefined (`w >>= 2`).
- The register tie between levelWidth and levelHeight is a priority difference of 8-16. A `levelWidth > 1` test
  whose two arms are identical merges after colouring, adds a width reference and puts width ahead. It gave 4/1 before
  the shared-size form made it unnecessary.
- The skip path's rasExt colouring (edi against ebp) depended on the block shape of the height test. Running rlab's
  generators (helpers/rlab/lgen.py, arms/gen.py) over the whole function on top of the shared-size form found the
  label form at once.

**Next:** #3039's seven parts need evidence or natural forms. Kit: helpers/r81b/ (vx.sh compiles one variant with the
logging VC6, dis.sh shows our code and the exe's side by side, pr.sh prints the skip path's colour nodes and products).
