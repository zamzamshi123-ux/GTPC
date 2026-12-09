# 2026-11-07: CTaskTimer::Stop's arithmetic

**Done:** found the source form of `CTaskTimer::Stop` that keeps the original's `dur - (now - start)`, and changed
`src/Game/Task/TaskTimer.h` to it: `GetTimeElapsed` tests `m_bIsActive` and returns 0 otherwise, as the original's
out-of-line copy at 62eba0 does. Nothing on `main` uses `Stop` or `GetTimeElapsed` yet, so nothing was accepted.

**Learned:** `cl` reassociates `a - (b - c)` into `(a - b) + c` in every straight-line form tried (about 30, in
`docs/symptoms/2026-11-07-1854-task-timer-stop-keeps-dur-minus-elapsed.md`), and a conditional return in the inlined
getter stops it even when the condition folds away. The original's out-of-line inline copies (62eb80, 62eba0, 62ebc0, in
`TaskAttack.cpp`'s range) were what showed the getter's shape.

**Next:** the drafts in open PRs that this fixes, checked against their branches with this header: #978 and #1001
(668640, 6686a0, 6694e0), #1010 (63ae60, 63aff0, 63b120, 63b2e0) and #1012 (6381a0) can be accepted once it lands.
