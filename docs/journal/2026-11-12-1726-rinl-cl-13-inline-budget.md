# 2026-11-12: rinl, measuring cl 13's inline budget

Task: VC6's inline budget is measured (RenderWare); find whether cl 13 has one for game code (per function, caller size
or unit; cost by callee size and nesting; `__forceinline` and where `inline` is declared; source order), then find
the game drafts where the original calls an inline this build inlines (or the reverse) and try natural fixes.

**Done**
- Generated test files compiled with the logging compiler and the game's flags (harness `build/rinl/lc.py`, experiments
  `e1.py`-`e9.py` in the worktree's `build/rinl/`). cl 13 has no budget a game function can reach: costs only start
  rising once the caller, with what it has inlined so far, passes ~68,500 `size68` units (~3000 plain statements). The
  rest (per function, `__forceinline` counts, declaration forms, nesting, argument costs) is in symptom
  2026-11-12-1726.
- Compared every draft's out-of-line calls with the original's (`helpers/callcmp.py`, 46 drafts with differences) and
  scored the inline-related ones with the logging compiler (`build/rinl/lu.py` logs one function's decisions in a unit,
  `lv.py` scores source variants by a callee's decisions, `tv.py` scores them with try-func).
- `CEntity::PreRender` (535fa0): `TheCamera.GetMatrix().GetRight() * 0.07f` lifts `operator*` over `inlS + 5`, so it
  stays a call as in the original, and the missile's branch gets PC's `CReplay::Mode != 1` test: 2487 bytes off to 17
  (tree distance x87 terms and one `push 1` left). Still a draft (compiled in the matching build, which still matches).
- `CCam::Process_M16_1stPerson` (5105c0): the attach switch's case 0 and default have to compile alike for the original's
  merged block, and the logging compiler shows the switch weighting its cases by label count; no natural form found,
  measurements added to its comment.

**Not inlining problems:** `ProcessSphereTriangle` (416ba0, tail merging of the same out-of-line calls), `TryToStartNewCamMode`
(51e560, all 16 `Magnitude` sites out of line in both; one fewer call here is a merge), and 68e950 (calls `operator-`
out of line at every site, as the original). `CPedPath::CalcPedRoute` (453690) was already scored (early 83 weighted 55);
`CProjectileInfo::Update`, `ResetAverageWeapon`, `ScanForCollisionEvents`, FollowPedFootsteps and KillPedOnFootArmed were
claimed in the last six hours and skipped.
