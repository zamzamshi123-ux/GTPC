# Two region cuts in one block each need an exact node count

Family: order

**Symptom:** in a long straight block of repeated calls, some copies' argument pushes come later than the original's
and others match. In `CHud::DrawRadar` (58a330) the four disc quarters are one block, cut into scheduler regions of 81
nodes (82, 82, 44). The second and fourth quarters' `CRGBA` pushes and `lea ecx` were late, because the second quarter's
pushes sat at the start of region 2 and the fourth quarter's start sat at the end of region 2, not in region 3 with its
pushes. A single bracket anywhere gave 11-16 masked, none exact.

**Try:** treat each cut as its own count and sweep the two together. Put k1 brackets ahead of the first cut and k2 in
the next region, then score the grid (`tools/rank-drafts.py`, about 3 s per variant). 58a330 needed exactly k1 = 3 and
k2 = 5. With k2 = 4, 6 or 7 it still failed. Only how many nodes sit in each region mattered, not where: every 3 + 5
placement tried matched. Brackets past the last cut (the fourth quarter) change nothing. Brackets round a bare
`RsGlobal.screenHeight - SCREEN_SCALE_Y(104.0f)` prefix added no node, because it's a shared temp. From the sched log, read
which quarter's nodes fall in which region before you choose the places. Tag the brackets unless something backs them
(#2776).
