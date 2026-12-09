# 2026-11-18: hd32, GenerateRoadBlocks (4629e0) matches with a folded test (FAKEMATCH #3175)

**Done:** `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54) matches and is accepted. Its asm and its funclet's are gone.

I scanned the matched functions for blocks reached only from before a loop but laid inside its span. 11 functions
have one. I read six of them, then compiled three of them with the NOLAYOUT C2 (no late pass) and the stock C2:
`HandlePadButtonDown` as a toy, `CPhysical::ProcessCollision` and `CPathFind::DoPathSearch`. That shows the order before
the late pass and after it.

**Learned:**
- In every hit, the late pass moved code that lay between a `jmp L` and L to just after the first unconditional `jmp`
  after L.
- The code was there in the reverse postorder because something after it had already been reached by an earlier edge:
  - an else arm that rejoins;
  - an else arm that leaves by `goto`, inside an outer `if` whose false edge reaches the loop first (ProcessCollision);
  - an earlier loop's exit (DoPathSearch).
- 4629e0's outer test is its first branch, so nothing reached the batch first. With a local test folded after the walk,
  the order before the late pass is the tests, the init, the init's `jmp` to the batch, the store with its `jmp` to the
  script road block, then the batch. The pull then gives the original's 0x959 bytes (rank-drafts 0, try-func matches).
- `if (1)` and `if (true)` are folded by the front end and give the old layout.

**Decided:** accepted with `bool bTrue = true; if (bTrue)` round Android's outer test and the init. The else arm ends in
`goto Script;`. All of it is tagged FAKEMATCH under #3175, which names ProcessCollision's natural form as the closest
precedent. The draft's long notes block is replaced by a short comment, as the function now matches.

**Next:** #3175, the statement that made the original's edge. It would be a test that only cl's optimiser folds, ahead
of the outer test, whose false edge goes to the batch.
