# 2026-11-18: hd18, GenerateRoadBlocks (4629e0): edges injected into C2's IL (notes only)

**Done:** worked on `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54) from the compiler side. I added hooks to a scratch copy
of hd11's logging C2 (`scratchpad/hd18/c2/hook.py`, and `drop.py` for the first single-site copies). They retarget a
do-nothing probe's goto to any label at one of ten passes, or delete the probe at another, chosen by environment
variables. Then I enumerated where the edge from the else path goes and when it lives:
- 288 source-level probes (8 sources x 18 targets, dropped at `1075632d(1)` or before 1071c3bd);
- 66 injections before the reverse postorder (22 labels x 3 drops);
- 153 after 107355ee, 1072d87e or before 1071c3bd (17 labels x 3 drops);
- a probe from the Width arm's end to the store;
- hd14's p9 under the same scoring.

**Learned** (docs/symptoms/2026-11-18-0108-*):
- C1's IL, from the `order il` dump, puts the outer `&&` as two jccs to the else head. The else arm comes after the then
  part, and the node loop is test-at-top with an increment block and a jump back. The probe `if (v) goto X;` is
  load, compare, `jcc(==0) next; jmp X` (ops 28f and 290). By 107355ee it is a single `jne X`.
- An edge into the node loop that is alive when 107355ee runs changes the loop's code (bound not hoisted, test flipped,
  8-15 of 49 blocks paired). That holds for every target and every earlier start, the source included. hd14's p9 is
  the same (15 paired).
- The same edges added after 107355ee leave every body and register intact, even through register allocation. But the
  order is the draft's, as the reverse postorder is already taken and loop passes only move blocks out.
- So no edge from the else path into the loop, alive over any one interval, reproduces the original's layout. Placing
  the chain needs the edge at the reverse postorder. Keeping the chain in the span needs it at the loop passes. Keeping
  the loop's code needs it gone by 107355ee.

**Decided:** notes only (the maintainer is on the function at decomp.me). The draft's comment block gets a summary. I
didn't get to step 2's survey of C1 forms (EH states, inline expansion, `MIN`) beyond the probe's own IL, as step 1 found
no target edge to look for.

**Next:** two leads, neither tried. The first is a loop the loop pass leaves alone (flag 4: function `+84h` bit 40000h or
symbol `+20h` bit 1000h). Find what sets those bits. With them, an exit edge from the Width arm to the chain at the
reverse postorder (bodies intact, shown here) might be enough, if the outer tests' jcc targets the then part. The second:
check whether the original's chain place could come from a late pass acting on a jump that only exists after `order regs`.
The hooks make either quick to test: `HD18_INJAT`, `HD18_INJ`, `HD18_DROPAT`, `HD18_REBUILD`, `HD18_PEEK`, with
`tools/ev18.py` and `tools/hbatch.py` in the scratch folder.
