# 2026-11-15: solo98, RenderWare's last 27 functions

**Listed** (`report.py --summary`: 1,513 of 1,540): 27 drafts. Claimed by others and left alone: 805f40 and 749f70
(rwz2 on #373/#337), 7f5b10 and 816a80 (rwz2 on #341). The other 23 taken: 74ca90, 752320, 754e20, 7578c0, 759790,
75b780, 75e5e0, 75f0b0, 761170, 763310, 7c78a0, 7c8060, 7c90d0, 7c9680, 7c9da0, 7ca240, 7ca330, 7ca410, 7ffff0, 8001e0,
80e270, 8149e0, 81f360.

**Done**
- `_rwD3D9RasterSetFromImage` (8001e0) matches: image set in both arms of the resample test (`image = imageIn` as the
  else), so VC6 stores it once after the join; the palette format tested as `format & (PAL4 | PAL8)` in both tests,
  with no `palettised` local; and the inlined 16-bit helper's palette loop stepping the source before the destination,
  as its other loops do. It's count-fragile: 1 to 4 (mod 64) more locals in the caller swap one loop's two exit reloads.
- `_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0): 76 lines off to 5 with libGTASA's `node` and `ltm` locals in the
  no-matrices loop, which turns every loop's scratch registers to the original's. Left: two pairs of stores in each
  loop come in another order (the eax store has the counter's reload after it, so VC6's scheduler puts it first).

**Learned** (symptoms 2026-11-15-0134-*)
- A variable set in both arms is stored once after the join; a flag local tested twice and the expression written in
  both tests compile differently under VC6.
- Two reloads at a loop exit are issued as inserted, and the order can move with the declaration count (a window of 4
  in 64 in 8001e0) but not always (7ffff0 didn't move with 1-67 declarations anywhere).
- A DWARF local that was worse before another change can be the fix after it: retry them.

**Tried, unchanged** (notes in the drafts): 7ffff0's reload order (declaration counts, helper parameter forms); 7c8060's
RLE statement orders with n first and last (16-18 lines); 752320's D3DCOLOR remainder split or bracketed (4-7 lines,
against 2); 7ca330's term order and 74ca90 read only (74ca90's numVerts reload needs the constant 1's temporary, tv0,
to have a positive weight so it takes edx, by the colour log).

**Left** (all still drafts): 7ffff0 (reload order), 752320 (D3DCOLOR remainder operand order), 7c78a0 (store order),
7c8060 (meshRLECount block scratch registers), 74ca90 (numVerts' later range takes edx), 7ca240/7ca330/7ca410/7c9da0
(float term order), 763310, 75b780, 759790, 75e5e0, 761170, 7578c0, 7c9680, 7c90d0, 80e270, 754e20, 81f360, 8149e0,
75f0b0 (register allocation and larger gaps, not worked further).

**Next:** 7c78a0's store order is the closest: find what makes the eax chain shorter in the original's scheduler region.
