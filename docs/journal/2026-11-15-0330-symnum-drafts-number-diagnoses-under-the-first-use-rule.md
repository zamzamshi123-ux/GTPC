# 2026-11-15: drafts' symbol-number diagnoses redone under #2565's first-use rule (symnum)

**Done.** Grepped the game drafts for number/pool/`$T`/tv diagnoses and took the unclaimed ones (6feda0, 575130,
738b20, 6d85f0; 5f1fa0 and 6ea260 were looked at and turned out not to be number diagnoses). Logged each with the
idac1 kit's sym/free hooks and the commute lines, and rewrote the diagnosis with the rule that C2 numbers params,
named locals and `$T`s at their first use in pass 1 (before the inliner, never freed there). Notes only; no draft moved.

**Learned.**
- `CreateRoadsignAtomicA` (6feda0, 8 masked): the adds need 2 * (tv mod 1024) > trans.y > scale.y ($187); with tv1094
  the upper bound is 140, below scale.y, so trans's number can't be the fix. Two more pools of late temporaries are needed
  (tv1158), about 39 more early temporaries ahead of the loop (c0 slack 6). That's why the old bracket and `fDummy++`
  probes matched: their nodes, not their numbers.
- `PrintMap` (575130, 8 masked): the products' `$T`s are inlined StretchX/StretchY return temporaries (two returns, kept;
  each site holds two numbers). Test and CRect share their tvs, so the original's orders pin the tvs to exactly 12 or 13
  lower (14 turns the test's $1025 round). Named locals shift the test's and the CRect's sites alike, wherever they are.
  Hoisting the stretches into locals changes the code (626 masked).
- `CProjectileInfo::Update` (738b20): moveVec's Magnitude already sums x, z, y on main (x numbered in pass 1, y/z split
  later), so that bullet is resolved.
- `FlyingControl` (6d85f0): the dot products' x members are numbered in pass 1 and y/z at a later split, all past 2048,
  so their order comes from 16-bit hash wraps; a declaration's place can't move it.

**Next.** None of these has a natural lever left in the numbering. 6feda0 needs a source of ~39 early temporaries ahead
of the vertex loop, and 575130 needs 12-13 fewer late temporaries ahead of the section loop.
