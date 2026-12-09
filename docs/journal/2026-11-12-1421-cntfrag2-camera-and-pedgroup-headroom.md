# cntfrag2: headroom for 51b120, 518500 and 5f8180

Task: after #1980, give Camera.cpp's 51b120 and 518500 and PedGroup.cpp's 5f8180 as much room as possible against
header symbol counts, ideally with natural placements, and drop PedGroup's pad if possible.

- Baseline (0-64 sweep at line 1 of Camera.cpp): 51b120 matched at 23-65, with 1 up and 41 down. 518500 matched at
  60-67, +5 and +9, with 3 up and 4 down.
- 518500: inserting before every top-level position, even just ahead of the function, broke it, and so did unused
  locals at the top of its body. nbody.py (from cntfrag, #1999) puts the boundary at `char *pText =
  TheText.Get("BUSTED");`, so the function follows a string literal. It already sits in the middle of its window, so
  there was nothing to do.
- 51b120: moved the CHandShaker block. Ahead of CIdleCam it got 25 up and 17 down, ahead of GetBoundRadius 28/14, and
  after the includes 27/15. I kept the CIdleCam placement because it follows Android's order and is the most central.
  The whole-unit try-func is identical. In the /DNONMATCHING unit compile, 51b120 now differs where it used to match,
  because the draft declarations add 26-46 symbols. Re-measured after merging main (#1999, Vector.h): unchanged. With
  `--others`, only these two functions in Camera.cpp react to the count.
- 5f8180: a single matching count of 64, whether the sweep is at line 1 or just before `CTaskComplexSequence();` in
  TaskBasic.h. Insertions after the includes or before the function have no effect. The function depends on the
  constructor's bucket alone, with no room on either side. Android's include order (pad removed) needs 22 more, so the
  pad stays and #1602 stays open.
- Checks: build.py matches, try-func --all has 0 failed, and build.py --nonmatching links. No drafts were added.
