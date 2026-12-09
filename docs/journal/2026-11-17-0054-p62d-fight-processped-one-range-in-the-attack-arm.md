# 2026-11-17: 629920 CTaskSimpleFight::ProcessPed: one more range in the attack arm's m_pAnim tests is the whole requirement

**Done:** started from p62c's form (currentCombo declared first, Android's mouse-aim arm: 81 masked, pPed 40, tv1182 41,
tv1007's edx piece 38) and looked for the last 2 points with try-func counts (about 3 s a variant) and the hooked
logging C2 for the prios.

**Learned:**
- A probe that adds exactly one referenced range to one block: an AND of the index with a value that's already a
  constant range (`aComboTime[m_nCurrentMove & 11]`). In the combo-time test's block, where tv1007 is referenced and
  pPed only lives, it gives tv1007 40 and pPed 39, and the whole function is the original's code but for the probe's
  own `and`. A value that isn't a constant range (7) adds nothing.
- Taking 2+ points off pPed elsewhere does too: the block arm's trailing BLOCK -> IDLE test written again in an inner
  arm gives pPed 36 and the original's registers everywhere, but the copies aren't cross-jumped (7).
- cl 13 folds away before colouring: KeepIt, casts on an index, named pointer/int locals copied from a member, a bool or
  float local used once right away, `== true`/`!= false` round float compares, brackets, declare-then-assign of the
  CVector locals that aren't call results.
- libGTASA's `cmp r0, #1` after the IsPlayer calls is on the `&&` columns, so it isn't an `== true` in the text.

**Decided:** no code change: every no-code form tried leaves 81, and the probe and duplicate forms add code. The draft's
note has the requirement and the list.

**Next:** a statement form, backed or tagged, that puts one more referenced range in the 0.9f, fire-time or combo-time
test blocks (or two in pPed's unreferenced blocks) without code. Kit: build/p62d in the worktree, helpers/p62d.
