# A case written last for a tail merge can still be laid out with its jump table's group

Family: flow

**Symptom:** an empty case (`case A: case B: return 0;`) merges into the wrong case's `return 0` (2 bytes off: one
`je` and one table entry), because cross-jumping merges it into the `return 0` written last in the source
(2026-11-14-2316). Moving the case that should keep the copy to the end of the switch fixes the merge but moves blocks:
that case's body still sits among the other cases reached from the same jump table, after them rather than in its old
place (42 bytes off). Moving the empty case anywhere changes nothing.

**Try:** move the case to the end of the switch together with the cases that come after it in the original's layout
and are reached from the same jump table, in the same order. Bodies seem to be laid out grouped by the table or compare
that reaches them, in source order within each group. In `MainWndProc` (747eb0) WM_DESTROY/WM_CLOSE alone at the end
went after WM_KILLFOCUS and WM_SETFOCUS. WM_DESTROY/WM_CLOSE, WM_KILLFOCUS and WM_SETFOCUS at the end, with WM_SIZE and
WM_ACTIVATE left first, matched. So did all five of that table's cases at the end. This replaced a `goto` to a `return 0;`
after the last DefWindowProcA (#2660).
