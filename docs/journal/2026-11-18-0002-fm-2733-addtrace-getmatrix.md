# 2026-11-18: fm-2733, CBulletTraces::AddTrace (723750): the camera rows through GetMatrix() (FAKEMATCH gone)

**Done:** `CBulletTraces::AddTrace(CVector *, CVector *, float, UInt32, UInt8)` matches with its six dot products
reading the camera rows as `TheCamera.GetMatrix().GetRight()` / `GetUp()` / `GetForward()` instead of
`TheCamera.m_cameraMatrix.Get...()`, and with both dead `bDebug` blocks of #2733 removed. try-func, the full build,
`try-func --all` and the nonmatching build all pass. The tag is gone (closes #2733). The work was started by an agent
that hit a usage limit (it found the form); this session checked and finished it.

**Learned:**
- The two dead blocks were only standing in for the extra inline level: `CCamera::GetMatrix()` (Camera.h's
  `CMatrix &GetMatrix() { return m_cameraMatrix; }`) is inlined once per call, and the temporaries its inlining makes
  are the "late temporaries ahead of the rows' overflow pool" and the right row's y/z renumbering that asm8's notes
  measured. Whole-pool shifts in the commute log with no instructions to show for them are worth checking against an
  inline getter before reaching for dead code.
- Android's units read the camera matrix as `TheCamera.GetMatrix()` in about ten places, so it's the natural spelling,
  though Android's AddTrace itself names `m_cameraMatrix` (its rows differ: y forward, z up).

**Next:** other FAKEMATCH tags whose workaround moves value numbers by pools may have the same cause: try the
member's inline getter (`GetMatrix()`, `GetPosition()`, `GetForward()`) where the text reads a member directly.
