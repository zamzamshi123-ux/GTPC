# lexblk: libGTASA's lexical blocks against the game drafts and frame FAKEMATCHes

A sweep for #2763's lever (a DWARF lexical block that starts after an inlined call or a statement of its own `if` body
is a nested `{ }` Android's text dropped, and it keeps initialiser temporaries out of escaping locals' slots). No draft
or frame FAKEMATCH has one this text lacks: every block the DWARF has is in this text already, or the function is
PC-only. One matched function, Process_DW_HeliChaseCam (51a740), gets its block (below).

## How

For each function, `locals.py` gives the blocks and their ranges and `lines.py --cols` the rows. A block whose first
instruction is fallen into from a non-branch instruction of the main file (a call, a store) starts in the middle of
its parent's code, which is the 51b850 shape (Reset's inlined copy just before the lamp-post block). Blocks that start
at an arm or a loop body follow a branch. That check found 51b850's block again and, over the rest, only loop
counters' `for` scopes, the SDK macros' `{ RwV3d tempV3d; }`, address set-up at line 0 and arms whose test was
scheduled into the block.

## What was checked

- Drafts: 4c8e60, 4629e0, 5f1fa0, 60dc50, 5dad00, 629920, 63e990, 68dc60, 6aab50, 738b20 (DWARF compared local by
  local and block by block), 527fa0 (tcam's note: its blocks are this text's), 4c4570, 4dd4a0, 70e1c0, 70e2d0 (no
  blocks in the DWARF). 4e7990, 745920, 710d50, 45d060 and 4caae0 have no libGTASA copy. Skipped as held: 426ef0,
  42de80, 70a960, 6ee5a0, 6e1a60, 58a330, 45f380, and the fleet's (575130, 457410, 40c6b0, 6513a0, 714650, 5d9900,
  6d85f0, 4dfe30, 46b460).
- Every function with a FAKEMATCH tag in src/Game that has a libGTASA copy (156), through the same check; the frame
  ones by hand: #2552 (ProcessBuoyancy's splash block is compiled out on Android, so the DWARF has nothing there),
  #2748 (ProcessLookAroundCam is PC-only), #2739 and #2155 (the blocks are the text's), #1067, #2712, #2658, #2197,
  #2514, #2238, #2101, #614, #1273 (no nested block missing).
- 4c8e60 (claimed on #96): the extra-atomic arm's DWARF-only `RpAtomic *pAtomic1` changes nothing (155 bytes), and
  Android's form without the draft's vecPos locals is 891. Noted in the draft.

## 51a740

In the collision slow-down `if`, libGTASA's block holding `CVector d` starts at d's own subtraction, after the
`gTimeSlowTime-- < 0` test (the body's earlier statements are outside it; its statics are listed at function level by
this clang), so d sat in a `{ }` of its own. Added: the function still matches, in the build. FAKEMATCH #2103's
bracket round src.x's lerp is still needed with it (14 bytes without).

Scripts, kept outside the repo in helpers/lexblk (bstart.py: per-block "what falls into it", cmp.py: each DWARF
local's depth and position in our text, blk.py: compact block tree).
