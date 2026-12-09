# A DWARF lexical block round the rest of a body is an `if`, not an early return

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: flow

**Symptom:** a function's tail is right but for where one register is saved or where a shared `return` block is laid
out, and every early-return spelling of a middle test gives one of two wrong layouts. `CTaskSimpleStealthKill::ProcessPed`
(62e540) was a draft for that with `if (m_pAnim == NULL && m_bAnimAdded) return false;` (Android's form): edi saved at
entry where the original saves it after the first test, or (as separate ifs) the `return true` block placed after the
tests instead of at the end. About 60 forms had been tried, none with the body nested.

**Try:** `tools/locals.py` in ../gtasa-android. A local declared in a `{ ... }` lexical block that the draft has at
function level means the original's code there is nested. 62e540's `vecDelta` (10265) is in a block running from the
SetFlag call to the end, and line 10260's rows are at columns 5, 13 and 17 (`lines.py --cols`), which is
`if(m_pAnim || !m_bAnimAdded)` with one tab: under r15c clang that line gives rows at 5, 13, 17, 5, the original's,
where Android's `if(m_pAnim == 0 && m_bAnimAdded) return false; else { ... }` (which has a block too) gives 5, 18,
21, 5. With the rest of the body inside `if (m_pAnim || !m_bAnimAdded) { ... }` and one `return false;` after it, it
matches.
