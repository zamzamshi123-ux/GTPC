# VC6's CameraSync region count needs a paren node between each product's `fmul` and its store, and no single readable pair sits there

Family: floats

**Symptom:** a VC6 block has every x87 instruction of the original, but a few integer ones (pushes, copies, an
`fstp st(0)`) sit among the wrong x87 ones at the block's end. It's the scheduler's 82-node region cut
([VC6's scheduler](../decompiling.md#vc6s-scheduler)), and a cl 13 site of this kind was paid by spreading single
bracket pairs ahead of the cut
([11-25-1302](2026-11-25-1302-a-scheduler-region-count-is-paid-by-single-bracket-pairs-anywhere-ahead-of-the-cut.md)).
So the same is tried under VC6: CameraSync (7ee5a0) with CameraBuildPerspViewMatrix inlined, and
CameraBuildParallelViewMatrix (7ef1f0), #2291 (bacamera.c:191 and 353).

**Try:** under VC6, count where each `#611` sits, not only how many there are. cl 13's `#615` competes only for the
integer slot, so in an x87-bound region its place hardly matters and a count ahead of the cut is enough. VC6's `#611`
issues alone and delays what depends on it by a cycle, so its place matters as much as its count. sch (2026-11-25,
#4127; kit `~/.cache/gtasa-pc/fm/sch/kit/`, `lg6.sh`, `persp.py`, `grid2.py`, `regs6.py`, `cnt6.py`; the simulator
`~/.cache/gtasa-pc/ida/vc6cs/kit/sim6.py` replays 6 of 6 of CameraSync's regions) found:

- With the tagged macros CameraSync's big block is 186 nodes, regions of 81, 81 and 24 (34, 35 and 3 parens). With
  rwplcore.h's RwV3dScale and RwV3dIncrementScaled it's 174 (81, 81, 12; 30, 29, 1). The twelve extra nodes are one
  `#611` per product, between its `fmul` and its store or `fadd`. They put 4 more nodes ahead of the first cut and 12
  ahead of the second, which lands the third region on `at.z`'s copy load.
- Every on/off combination of the six readable whole-right-hand-side pairs (both scale lines of both halves, both
  position lines) with and without the line-1 member bracket, 128 forms with the SDK macros: none matches. The best is
  36 bytes at +120. The x half's whole-right-hand-side pairs break earlier, at +7a, as they renumber the address
  temporaries whose ranks order the dot products (mod 4).
- All six pairs together give 180 nodes, 64 ahead of the second cut against the original's 69 (the SDK's 59), and 32
  ahead of the first against 34. Each pair adds one node; taking out a member bracket takes one off (`m2x`/`m2y`
  break at +e). `-RwV3dDotProduct(pos, at)` for pos.z adds 13 nodes, all behind the cut (37 bytes).
- `(RwReal)scale` as the macros' scale argument makes no node: VC6 folds a cast of a float local (43 bytes; 36 with
  the pairs).

So the readable single pairs give at most +5 of the +10 needed ahead of the second cut, and none sits between a
product's `fmul` and its store, which is where VC6 needs them. What gives the count is a second bracket per product
(`((a->x * s))`), `((RwReal)(a->x * s))`, or a named temporary per product, twelve used-once locals the DWARF doesn't
have, which is still a pad. CameraBuildParallelViewMatrix needs the same count in its second half. #2291 stays tagged.

The same pass found that CRoadBlocks::CreateRoadBlockBetween2Points (4619c0, #2751, roadblocks.cpp:408) isn't a
scheduler site: its kept dead flag block acts on C1's split-member numbers, the operand ranks of the four
`+= GetTranslate()` sums (pd3's table: OurMat.tx/ty `$1193`/`$1194` against the boxes' `$1165` to `$1171`), with no
`#615` or region cut involved. That's a locals-numbering lever
([11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)),
so an `if (0)` should match it too (not measured).
