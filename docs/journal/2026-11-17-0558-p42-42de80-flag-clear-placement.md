# 2026-11-17: PickNextNodeRandomly (42de80): the traffic flag's clear sits ahead of the link's region test (207 -> 108)

**Done.** Masked read of the draft (registers and esp slots masked, 53 lines left) found one misplaced statement: in the
second and third neighbour loops the original clears GoingAgainstTraffic in the TempLink block, ahead of the link's
region test (`mov edx, [eax + 96f854h]; xor bl, bl; test edx, edx; je` at 42e276 and 42e3d3), where the draft had
Android's clear inside `if (IsRegionLoaded(TempLink))`. Moving it there takes rank-drafts from 207 to 108 (62 -> 48 with
registers masked, 53 -> 39 with slots too) and the code from 3542 to 3575 bytes (the original's 3591). Still a draft.

**Learned.** libGTASA's rows back the place: in all three loops the region test (5125, 5162, 5197) is followed by one
line only before the Node1 test (5129, 5164, 5199), so the clears aren't inside it, and the two-line gaps after
FindPathDirection (5121-5123, 5158-5160, 5193-5195) fit them ahead of `TempLink =`. Loop 1's flags live in memory, so
its clears give the same bytes on either side of `TempLink =`; loop 3's before it gives 108 (109 right before the
test); loop 2's right before the test 108, before `TempLink =` 144 (loop 2's Loop then takes a register, which the
original's doesn't). Placements in the block before (ahead of the NewNode test) give 120-184 even where the size comes
out exact. Also measured: guarded do-whiles for loops 1 and 3 (228-271), the long-link sum bracketed (104 plain, same
masked) or y term first (137); the x87 order there is the add's commute ranks (y term `209.fae3` against x's
`209.5a1a`, from the GetCoors temporaries' symbol numbers), not a source order.

**Next.** What's left is allocation: Loop's head piece in ecx at loops 1 and 3 (the back edge's reload jumped over on
entry, with the increment in its own piece), FoundNewLink split through TempLink's slot [esp+58h] into bp at the shared
tail, loop 2 keeping NewNode in [esp+2Ch], and the link region loads that cl folds into `cmp [mem], 0` where the
original loads edx. Kit: `.wt/p42/build/p42/` (var.py scores a variant three ways in ~4 s; pas.py prints a range's
per-block priority terms from a log made with p62d's hooks).
