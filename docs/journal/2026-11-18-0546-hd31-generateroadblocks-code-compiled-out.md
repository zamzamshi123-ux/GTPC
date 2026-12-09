# 2026-11-18: hd31, GenerateRoadBlocks (4629e0): code compiled out on PC (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), I read libGTASA's rows (`lines.py --cols`, and the raw
`--debug-line` rows) next to Android's text. I looked for lines with no code that could have held a statement PC compiles
to nothing, and tried code-free constructs there with `rank-drafts.py`, raw and masked.

**Learned:**
- These lines between statements have no rows:
  - 177-185: nine lines after the InOrOut reset, before Batch at 186:11.
  - 204-207: inside the Distance test, before `if (!InOrOut[ListNode])` at 208:12.
  - 211-216: after `InOrOut[ListNode] = true` at 210:27, before the random test at 217:13.
  - 233-236: at the Width == 0 arm's top, before its loop at 237:12.

  Every statement's column matches Android's nesting, one tab a level.
- Neither bGenerateDynamicRoadBlocks store has a line. The true one is `0:25` in the loop's preheader. The false one,
  which both outer tests' `beq` reach, is in a line-0 run that clang lays right before the Width == 0 arm.
- I tried seven code-free constructs at five places: the four gaps and the Width arm's end. They were:
  - an empty static inline, one taking pNode, and one taking `pNode->GetCoors()`;
  - `if (0) HdExt(1);` and `if (0) bGenerateDynamicRoadBlocks = false;`;
  - an inline with an empty `if` on the flag;
  - `do { } while (0);`.

  All 35 give the draft's bytes exactly. A real call at the Width arm's end moves the count (79), so each form was
  compiled. What such a statement leaves is gone before the reverse postorder, so it can't be the store copy after
  the Width arm that hd24's remnant needs.

**Decided:** notes only. Nothing is invented, so there's nothing to tag.

**Next:** hd24's open question stands. A store copy needs an edge from the Width arm that lives through the first loop
pass and is gone by register allocation. A statement compiled out by the front end or the early folds doesn't give
one. hd14's late-folding re-test is still the shape to check.
