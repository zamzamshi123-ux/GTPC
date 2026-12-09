# 2026-11-17: rxD3D9SubmitNode's last instruction: the zero's piece is cut, not short of uses (r80f)

**Question:** after #2998, `rxD3D9SubmitNode` (80e270) is one instruction off its SDK object (= the exe):
`indices != NULL` is `test ebp, ebp` where the SDK has `cmp ebp, ebx`, so the SDK still has the zero in ebx at that
test. What makes VC6 keep the zero's piece one block longer?

**Found:** extra zero uses don't do it. A zero store or a call with NULL arguments in the indices block, right after
the numVertices test, in the numIndices block or at the start of the unindexed path all come out as immediates. So
the piece is cut at the exit of the numVertices test's block, whatever follows.

Read from VC6's C2 (a copy in `~/.cache/gtasa-pc/ida/r80f/`, notes there): the piece builder joins blocks by the
anticipate/available masks (#2982), and the only thing besides a def that kills a value in them is an opcode-27
tuple. The conflict builder puts one at each pressure point, holding that instruction's ranges. When 3 or more ranges
are dropped at once (here 12, the zero among them, when indices takes ebp), one also goes on every boundary between
block groups, holding the whole dropped set. A logging hook (`~/.cache/gtasa-pc/helpers/r80f/t27hook.py`, on top of
sphook) shows both kinds carry the zero in this function, but not yet which block each sits in.

**Unchanged (probes):** primType loaded after the test, a 32-bit numVertices read, `!= 0` or a plain test of
numVertices, numIndices read before the indices test, `_rwD3D9SetVertexDeclaration` (the function) in either
fallback, hr assigned only in the indexed block.

**Next:** log the 27 tuples' blocks (the anchor instruction's block or IL number), find the one holding the zero at
the numVertices test's exit, then find what source moves it to the numIndices block.

Kit: `~/.cache/gtasa-pc/helpers/r80f/` (t27hook.py, zc.sh to check the indices test, v*.py probe sets for fwd's
80_run.py).
