# 2026-11-17: r759b, 759790's else-if arms and the block groups

**Done:** TriStripStripTris (759790) is unchanged (88, 36 with registers and stack masked, against the exe), notes
only. I logged the bestOffset round with sphook, t27b and grphook, and decompiled vc6split_GroupBlocksAndMark27 in
my own copy of C2 (through execute_python, because the decompile bridge was unreachable).

**Learned:** bestOffset is dropped with 15 other ranges when currentAttempt takes ebp. Its five arm blocks land in
groups 1 to 5: their preds are non-region test blocks (group 0, skipped), and the join comes later in IL order. The
join takes arm 1's group, so arms 2 to 5 each get an entry and an exit kill, and their defs go to the home. That is
the `refs=0` that #2955 saw. No ordering of the chain gets past this. The SDK object's arms need bestOffset dropped in
a round of 2 ranges or fewer (no grouping). The masked read shows nothing new: apart from registers, the only
differing statement is the known select. The whole chain as one `?:` carries the zero one test too far (99 / 39).
#3012's label lever has no target here, because the duplicated tails are already in the source.

**Next:** find which earlier pick decides how many ranges drop with bestOffset. Start from the `drop line=244` group
in the colour log, list the 15 other ranges, and see what would colour them before currentAttempt's pick. The kit is
helpers/r759b/ (r.py does a logging compile and an oc.py diff in about 17 s, rv.py scores rank-drafts variants in
about 3 s, and v/ holds the variants).
