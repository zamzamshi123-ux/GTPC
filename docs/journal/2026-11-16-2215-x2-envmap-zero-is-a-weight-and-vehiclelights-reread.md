# 2026-11-16: 5d9900's ebx zero fails on weight, not priority; 6e1a60 re-read (notes)

**Done:** read both drafts again with registers and esp slots masked, for a wrong statement, an operator overload, a
condition code or a call target. Then logged the colouring with the hooked logging C2. For 5d9900 that was the
constant split kit's relhook (cval lines) and splithook (pieces), followed with lineage.py. For 6e1a60 it was the
first colour pass.

**Learned:**
- 5d9900 CustomPipeRenderCB (with w16a's auto_inline probe, 67 / 11 masked): the loop's zero reaches the second pass
  as ONE piece over 42 blocks. That piece covers the else arm's fSpecular/fPower stores, the bEnvMap2 block's two
  compares and three default stores, and the tail's pushes and tests. Its prio is -152, above bSpecMap's -196, and ebx
  is still free when it comes off. But its weight is -4, so it stays in memory, and bSpecMap (weight 20) takes ebx at
  its turn. The piece of the three default stores only comes off in the third pass (weight 2). By then ebx has gone,
  so it takes ecx. The requirement isn't "outrank bSpecMap" (the zero already does) but a POSITIVE WEIGHT for a zero
  piece holding the bEnvMap2 block by bSpecMap's turn. The original's `xor ebx, ebx` piece (one load, three stores)
  is weight 4. Each probe store of 0 in the block adds 2 to the loop piece. Three probe stores recolour the whole
  function.
- 6e1a60 DoVehicleLights: no statement-level difference. In the first pass dotProd's integer range is dropped the
  moment colG takes ebp, so ebx had already left its free set. No range in that pass is coloured ebx before then, and
  every pick scores ebx at 100 times a reserved weight (ranges with ebx as their only free register).

**Decided:** notes only. The auto_inline probe stays out of the source: the helpers' unit is the maintainer's call.

**Next:** 5d9900, find what splits the loop's zero so that the bEnvMap2 block's uses form their own piece in pass 2.
6e1a60, find which range takes ebx out of dotProd's free set in the first pass. Kit: the worktree's build/x2, also in helpers/x2 (rv.py
variant scorer, lc.sh logging compile, v5d2.py variants).
