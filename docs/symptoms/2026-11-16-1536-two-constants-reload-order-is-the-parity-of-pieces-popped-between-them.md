# Two constants' reload order is the parity of the pieces popped between them

Family: locals

**Symptom:** two constants reloaded together after a call come out in the other order (`mov ebx, 2; mov ebp, 12h`
against the original's `mov ebp, 12h; mov ebx, 2`, CamControl 527fa0 at 528a64), with equal scheduler priority, and
nothing at their uses differs. relhook + splithook with constsplit's `lineage.py <log section> 7 13` follow both
constants through FIVE splits: in each split pass the dropped ranges are split in ascending range id, and each new piece
pops the next id off the free list (here ... 57, 474, 511, 510, 473, 471 ...). 2's range 30 took 474 and 511, 0x12's
range 34 took 510 and 473, and the reloads go in ascending piece id, so 474 (2) before 510 (0x12). The first-pass ids
(2 is 7, 0x12 is 13) only start the chain; which constant is ahead alternates from split to split with the free list.

**Try:** count the pieces popped ahead of the earlier range in the LAST split, not the constants' first uses: one more
piece there (a range below 30 split into one more piece, or one more dropped range below it) hands 2 511 and 0x12 473,
the original's order; one fewer doesn't. Pads (0-8 ints at five places), dead flag blocks with new constants and the
`== true` spellings in 527fa0 didn't move it (they don't change that pass's pieces), so look for a statement that
changes a constant's or a flag's cut there. Same mechanism as the variables' case (2026-11-16-0329), seen for
constants.
