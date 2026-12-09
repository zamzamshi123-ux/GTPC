# 2026-11-17: r759d, where 759790's later arms lose bestOffset

**Done:** TriStripStripTris (759790) is unchanged (88, 36 with registers and stack masked, against the exe), notes
only. I read vc6split_Rewrite, MakePieces, BlockMasks, AnticipateAvailable, ComputePrioritiesAndWeights and the
one-by-one drop path in my own IDA copy (ida/r759d). mcp__ida__decompile was unreachable, so I decompiled through
execute_python, as the IDA brief allows. I then checked the reading with a hook on a scratch copy of the logging C2,
which I restored afterwards (sha256 3a26956c). The hook prints, at each split round, every region block's masks and
the tuples that reference the split ranges, and it logs where each kill tuple is created.

**Learned:** arms 2 to 5 each carry a kill tuple after the def, and arm 1 doesn't. With the grouping on, the kill
is a group boundary (as #3031 said). With the grouping skipped for that round, it comes from 107453f8: VC6 grows
regions forward from the first live block, and a block whose successor already has a region gets a one-range kill
at its exit. That corrects #3040's "no kill at any arm", because its t27b hook only saw the set-holding kills from
10744000. So the split's refs=0 isn't a flaw in vc6split_Rewrite. It follows from the masks, and a def does leave a
value in a register when no kill comes after it. The rule and the corrected mask reading are in symptom
2026-11-17-1246. The `bestOffset = 0;` variants of #3040 do drop bestOffset in a round with currentAttempt and
bestSize, but they put kills in the test blocks (85 to 90 masked).

**Next:** no source form of the chain alone can work. Each arm has to be reached from one grouped region, which means
changing the drop round: currentAttempt should drop together with bestOffset (the SDK keeps currentAttempt in ebp
through the first two tests and reloads it on the later arms' edges) instead of taking ebp alone in pass 9. The kit
is helpers/r759d/: mkhook.py (install|restore; masks and kill tuples), masks.py (prints one range's blocks per round),
and r.py, only.py and vz.py from r759c, with their paths updated.
