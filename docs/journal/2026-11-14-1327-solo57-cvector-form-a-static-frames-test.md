# 2026-11-14: CVector's form A, the static-frames test and LookForChatPartners (solo57)

**Done**
- Followed solo53's lead (2026-11-14-1226): read the static-frames test's rows in CAutomobile::ProcessControl and
  CBike::ProcessControl with `lines.py --cols` and line-diff (with line-diff-fixup), and compiled candidates with r15c
  in a stub file, as line-diff folds a multi-line statement onto one line.
- The rows show the test written with leading `&&`/`||`, and each comparison with 2 more characters before its
  multiply than Android's text. `(v.MagnitudeSqr()) <= CMaths::Sqr(...)` gives Bike's rows exactly and Automobile's
  second line; Automobile's first line has one character more, not found.
- On cl 13 under form A (with solo49's five edits): 6b1880 matches with that form (any two bracket nodes in the test).
  6b9250 matches with none of 36 forms of its two comparisons, nor with its unused locals at 0-16 under the bracketed
  form. 66fda0 matches with one more node in either comparison, but the rows show neither comparison bracketed on its
  left, and the right side of the vDiff line has no row.
- `try-func.py --all` with A, solo49's edits, the bracketed test in 6b1880 and `(ms_fChatRange * ms_fChatRange)` in
  66fda0: `2 failed`, 6b9250 and the PedGroup pad 5f8180. That tree is not applied; this entry's edits list it.
- Details in docs/symptoms/2026-11-14-1327-*.

**Learned**
- r15c puts a comparison's compare row at the next `&&`/`||` when the right side isn't constant, and at the operator
  itself when it is (`< ms_fChatRange * ms_fChatRange` with a static const). Leading `&&` lines put every compare at
  col 3.
- On cl 13 a bracket round a MagnitudeSqr() call or round `CMaths::Sqr`'s product is one C2 node; brackets round a
  variable, a whole comparison or a constant product are none.
- CBike::ProcessControl's +1561 operand order is an early address temporary against a loop pointer, mod 4: 1 or 2
  more nodes (mod 4) between the test and line 1158 turn it the original's way, and then +2ca7 differs.

**Decided:** Vector.h stays as main has it, as the brief says when a function has no natural form: 6b9250 still
resists, and 66fda0's node has no evidence for where it goes. No source changes, no FAKEMATCH issues. The
VC10/dual rows and 451b70 weren't re-checked, as A isn't applied.

**Next:** under A, the edits to apply together are solo49's five (journal 2026-11-14-1129) plus
`(m_vecAverageMoveSpeed.MagnitudeSqr()) <= ...` and `(m_vecAverageTurnSpeed.MagnitudeSqr()) <= ...` in both
ProcessControls' static-frames tests (the rows show them). What's left: Bike's count between the test and line 1158
and at +2ca7/+350e (what its eight unused locals stand in for), and 66fda0's one node.
