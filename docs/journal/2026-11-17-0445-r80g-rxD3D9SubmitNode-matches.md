# 2026-11-17: rxD3D9SubmitNode (80e270) matches (r80g)

**Question:** #3000 found that the zero's piece in 80e270 is cut at the exit of the numVertices test's block by an
opcode-27 tuple (a VC6 kill marker), placed either at a pressure point or on a block-group boundary. Which tuple is
it, and what source change moves it?

**Hooks** (C2 copy in `ida/r80g`, kit in `~/.cache/gtasa-pc/helpers/r80g/`): r80f's `t27hook.py` read the caller's
saved esi instead of the anchor (after two pushes the anchor is at `[esp+30h]`), so it never saw a line. `t27b.py`
walks back from the real anchor to the nearest label. `grphook.py` logs each region block's group in
`vc6split_GroupBlocksAndMark27`'s second loop.

**Found:** the cut is a group-boundary tuple, made while processing the final `return TRUE;` block. That block joined
group 2 (the indexed path's end, its first grouped pred), but the numVertices test's block is in group 1. So the
pred edge from the numVertices test gets a tuple, placed after that block's last tuple, the jcc. In the instruction
list that is the start of the fall-through to the indices test, so BlockMasks kills the zero there.

**Fix:** a `return TRUE;` at the end of the indexed branch (after the `if (FAILED(hr))` fallback). The final return
block then joins group 1, none of its preds is in another group, and the indices test reads `cmp ebp, ebx` like the
SDK object. try-func matches, so 80e270 is accepted. Its five invented parts (#2998's identical-arms counter,
per-path lockedVertices, the fallback inside `if (FAILED(hr))`, the hr initialiser, and this return) are tagged under
cleanup issue #3002. Each of the first three and the return is still needed: taking one out gives 221 / 42 / 30 / 1.
The draft's old note history is condensed into the function's comment.

Symptom: 2026-11-17-0445.
