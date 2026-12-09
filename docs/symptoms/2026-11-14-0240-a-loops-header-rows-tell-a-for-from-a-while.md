# A loop's header rows tell a for from a while, and a run of lines with no rows before the brace is dead code

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** a tag says only a `while` keeps a call after the loop out of line, where Android has a `for` (#1803), or a
function's EH table has a state its code doesn't use, as if cl dropped a `new` (#1233).

**Try:** read the original's DWARF and line table in ../gtasa-android (`tools/locals.py`, `tools/lines.py --cols`). In a
`for`, the init, the test and the increment all have rows on the header line. In a `while`, the step has a row of its own
further down. `CQuadTreeNode::GetAllMatching(const CVector2D &, ...)` (552930) has `p_LinkNode` declared at
QuadTree.cpp:144 with `GetHeadPtr` inlined on that line, the loop test at 146:2, `Add` at 148 and `GetNextPtr` at 150.
That's `CPtrNode *p_LinkNode = m_DataItems.GetHeadPtr(); while (p_LinkNode) { ...; p_LinkNode = ...->GetNextPtr(); }`,
and it matches. `ForAllMatching(const CVector2D &, ...)` has the same rows (220, 222, 224, 225). `CSkidmarks::RegisterOne`
(720930) is the other way round: its first search has the increment at 598:12 and the compare at 598:32, both on the
`for` line, so there the `while` is ours, not the original's. Trailing dead code shows as lines with no rows:
`CEventHandler::ComputePedCollisionWithPlayerResponse`'s last rows are the evasive step at EventHandler.cpp:2325 and the
epilogue at 2369:1. The sibling `ComputePlayerCollisionWithPedResponse`'s last two rows are on consecutive lines (2575, 2576). So the
original had about 40 lines that clang dropped after the last step, which fits the extra EH state, but the rows can't say
what they were.
