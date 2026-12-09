# 2026-11-14: solo25, CWorldScan::ScanWorld's structure from libGTASA's line table

**Done:** took the game drafts above about 150 masked differences in solo19's ranking (re-measured on main), smallest
first. `CStreaming::ConvertBufferToObject` (40c6b0, 156) and `CClouds::RenderSkyPolys` (714650, 166) were read and left:
the first is the edi/ebp swap its comment describes (registers, not structure), the second the scheduler's regions.
`CWorldScan::ScanWorld` (72cae0, 195) went from 1764 bytes to 1001, 195 instructions by shape to 26, the frame and the
block order now the original's:
- the edge-walking do-whiles test with `&&`: the original has two branches there, the Floor compare first. The comment
  said the original worked out both sides of an `&`, but that was this draft's own code;
- the row loop's general case first, `if (i != iHighestY)`, on both sides (symptom 2026-11-14-0541);
- leftValue/rightValue assigned inside the inner do-whiles (libGTASA line 326, and this binary's store in the loop);
- the clamps as `if (temp > (int32)Floor(x)) temp = Floor(x)` and `while (i == ...)`, as this binary's compares order them.

**Left:** count's increment (the original's at the top of the loop, count in eax), one cross-jump that merges a whole
`Floor(leftValue - leftDelta)` where the original shares only the call, the `i = iLowestY` copy and one load's
schedule, each tried and written in the draft's comment.

**Rankings:** solo19's rank.py gives three drafts with one hunk far higher counts (6d05e0 220, 629920 559, 5f1fa0 850)
than sd.py gives on the same diffs (12, 14 and 71): rank.py's figure for a one-hunk diff isn't the count.

**Next:** the rewritten (R) drafts above 150 that nobody holds: 45f380, 457410, 614720.
