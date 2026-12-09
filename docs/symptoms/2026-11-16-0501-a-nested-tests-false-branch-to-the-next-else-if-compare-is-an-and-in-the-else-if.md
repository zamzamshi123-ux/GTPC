# A nested test whose false branch goes to the next else-if's compare is an `&&` in the else-if

Family: flow

**Symptom:** in an if/else chain on one value, ours jumps from a nested `if (p)` to the end of the chain (`je` long, to
the join), where the original's jumps to the next arm's compare (`je` short, to `cmp ax, 214h`), four bytes shorter.
The scratch register of the load before it was a turn off too (`mov eax` against `mov ecx, [esi+698h]`) and a loop head
later on was aligned in ours and not in the original. `CAutomobile::PreRender` (6aab50), the forklift's
`m_aCarNodes[CAR_MISC_A]` test.

**Try:** fold the nested test into the arm's condition: `else if (GetModelIndex() == 530 && m_aCarNodes[CAR_MISC_A])`.
libGTASA backs it: the test's line (7880) has the condition at column 10 and the member at 51, and the arm's body is at
the chain's depth (its call at column 25 of the next line, as in the other arms), where Android's `case 530: if (...)`
would be a level deeper. All three differences went with it.
