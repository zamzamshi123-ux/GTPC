# 2026-11-16: asm14, the game drafts at 17 to 60 masked instructions: CreateRoadBlockBetween2Points matches

**Done:** ranked the game drafts with `tools/rank-drafts.py` and took those between 17 and 60 masked instructions,
closest first, leaving out live claims: 60dc50 (asm13's), and 46b460 (the script command handlers, zyqvolt's). One
now matches, and four drafts got a measured note.

- **4619c0 `CRoadBlocks::CreateRoadBlockBetween2Points`** (40 masked to 0, FAKEMATCH #2751). It took three steps,
  each read off the logging compiler.
  - The `+= OurMat.GetTranslate()` sums are commute orders. OurMat's translation members (`$1192`-`$1194`) outranked
    the boxes'. A dead flag block reading `OurMat.tx`, `.ty` and `.tz` right after `Diff` numbers them first (40 to
    10). Reading them through `GetTranslate()` instead fixes only y and z (31). Adding `TowardPlayerUnit.y` and then
    `.x` to the front of the same read numbers the vector's y below its x, so the DotProduct sums z, x, y (8 to 2).
  - The cars' z adjustment `OurMat.GetTranslate().z = OurMat.GetTranslate().z - BoundBoxMin.x + 0.3f`. The compact
    exe computes `(z - min) + 0.3` (fld z; fsub; fadd 0.3), so this is from the bytes, as opx noted on 11-13.
  - The last two hunks were scheduler regions:
    - In the barrier block, SetTranslateOnly's `mov edx` was the last of an 82-node region, so it issued early. The
      original's cut is one node earlier, which a bracket's `#615` gives.
    - In the shared RotateZ tail, the `lea ecx, OurMat` went in cycle 0 beside the `fstp`. Brackets round all five
      `RandomRot` right-hand sides give both. A bracket in the barrier's `AlongLine` sum does the barrier part too, but
      takes line 820's columns off libGTASA's (line-diff), where 834's doesn't.
- **Notes only**, one measured line each:
  - 4caae0: the colour log shows the cube byte's tv331 taking ecx in the second colouring, before srcTopRaster's piece
    exists.
  - 745920: #2742's in-place def with the reader after the test keeps the home store; a second `vm.flags & 1` in the
    && chain under the flag narrows.
  - 70e2d0: a dead block's colour member reads change nothing.
  - 5f1fa0: the sphere address's induction tv2068 has rank 0x500 against the load's 0x0008, so it would need a
    multiple of 1024.

**Left, with why:**

- 738b20: needs Android's active test with pProjInfo still spilled at its definition. No lever lowers its colouring
  without code.
- 68dc60: a store block's layout. Recorded probes of gotos and dead blocks keep it after its test.
- 4c8e60: the frame list wants three reference counts moved at once.
- 70a960, 58a330, 4c4570, 63e990: many separate x87, frame and register hunks each. No single lever fits, and nothing
  was compiled for them.

**Learned:**

- A dead flag block's member reads number a split struct's members only when written as members (`OurMat.tx`). Through
  an inline returning a reference (`GetTranslate().x`) it moves less.
- Its reads also renumber every local first read after it. So a vector the block doesn't read (TowardPlayerUnit here)
  moves too, and may need reading in the block in the order wanted.
- A free `lea` beside a region-start `fstp`, and a load that's the region's last node, are both region-node questions.
  Brackets' `#615` nodes settle them.
