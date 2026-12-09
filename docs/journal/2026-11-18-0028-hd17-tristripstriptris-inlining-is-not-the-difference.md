# 2026-11-18: hd17, TriStripStripTris's inlining is the exe's

**Done:** TriStripStripTris (759790, #346) is unchanged at 88 lines, 36 with registers and stack masked
(`rank-drafts.py`). This PR only adds notes. I checked the inline log of the logging VC6 and tried about 115 variants:
the select's forms and where they go, where `bestSize = 0` goes, EDGEAVAIL's comparison forms, and the local types.

**Learned:** the inlining is not what differs. The draft is 2772 nodes, and its only expanded callee is
TriStripBinEntryArrayDestroy (158). TriStripBinEntryArrayCreate (365), TriStripMarkTriUsed (546) and TriStripFollow
(789) never get a verdict. Each is 175 or more and has two callers, this function and TriStripStripTrisExhaustive,
so VC6 never offers them. That gives the exe's calls whatever this body's size is. The size matters only to
TriStripMeshGenerate (1249, budget 2498), which has to keep its call, so the body must stay over 2498 nodes (the
sp2 limit). The 36 masked lines are all colouring and its effects: the zero in ecx through the first EDGEAVAIL
pair, currentAttempt in ebp, bestOffset in eax in the arms, and the late layout's copy of the else's join.
`!= NULL` / `== FALSE` written into EDGEAVAIL gives the same bytes, since VC6 folds them before it counts the
constant temporaries.

**Decided:** notes only. No variant got under 88 / 36. The closest were the `?:` at the pass top (84 / 41) and
bestSize at the else's top (89 / 37). Both are worse masked, and masked is the count that shows the statements.

**Next:** as r759d said, the lever is which round currentAttempt drops in, not a source form of the chain or the
select. Kit: scratchpad/hd17/v/sweep.py (the placement sweep), run.sh, rank.sh.
