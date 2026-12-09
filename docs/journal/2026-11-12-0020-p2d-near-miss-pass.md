# 2026-11-12: near-miss pass p2d (drafts at 0.90-0.95)

**Done:** 26 drafts scoring 0.90-0.95 on 3c0fa9e61. Matched `CTheScripts::RenderAllSearchLights` (493e30),
`CTaskSimpleArrestPed::StartAnim` (68b7e0) and `CEntitySeekPosCalculatorRadiusAngleOffset::ComputeEntitySeekPos` (6946f0).
StartAnim's null test reads `m_pArrestedPed->GetPlayerData()->m_ArrestingOfficer` itself, with Android's local taken inside
the nested block (Almamu's agent had found the same with the test moved into the outer `&&` chain; the nested form keeps
Android's shape). Comments of the drafts tried further say what else didn't move them.

**Learned:** two structural fixes the bracket and locals searches can't find (symptom files of this time): a block's
`CVector` copy declared at the function's top, and a `CVector` set component by component instead of through its
constructor. `sub_70fa70` (70fa70) compares clean with `/DNONMATCHING` but is a register-argument static: it only gets
cl's ecx/edx convention while one of its callers (both drafts, 70fae0 and 710310) is compiled in the file, so it can't be
accepted on its own. Sweeping every block CVector of nine other drafts through both forms (`build/p2d/cvsweep.py` in the
worktree) moved none of them.

**Next:** 70fa70 can be accepted as soon as either caller is compiled in the matching build.
