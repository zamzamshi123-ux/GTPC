# VC6: a group-boundary kill for a jcc's taken edge lands on its fall-through

Family: locals

**Symptom:** a constant (or other split range) is in a register in the SDK object up to a test that comes right after
an earlier jcc, but our VC6 code ends its piece at that jcc and uses an immediate (`test ebp, ebp` where the object
has `cmp ebp, ebx`). Extra uses of the value after that point don't help: they all become immediates. Seen on
`rxD3D9SubmitNode` (80e270), where `if (numVertices > 0)`'s jcc goes to the final `return TRUE;` and falls through to
`if (indices != NULL ...)`.

**Try:** when 3 or more ranges are dropped at once (here twelve, when indices takes ebp), VC6's
`vc6split_GroupBlocksAndMark27` (C2 10743bda) puts the region's blocks into groups. Each block joins the group of
its first grouped pred, or failing that its first grouped succ, while that group's union of pressure-point registers
(block +54h) still leaves a register free. On every edge between groups it puts a kill marker (an opcode-27 tuple
holding the whole dropped set). For a pred in another group the marker goes after the pred's last instruction. If
that instruction is a jcc, the marker sits on the jcc's fall-through, the edge it was never meant for, and every
piece of the dropped set ends there. To fix it, change which group the jump's target joins. Here a `return TRUE;`
at the end of the indexed branch took the indexed path's end out of the final return's preds, so the final return
joined the numVertices test's group and the marker went away (1 -> 0; tagged FAKEMATCH #3002). To see the groups and
markers, `~/.cache/gtasa-pc/helpers/r80g/grphook.py` logs each region block's group, label and lines, and `t27b.py`
logs each marker's anchor (label, jumps passed, line). Both go on top of vc6spill's sphook.
