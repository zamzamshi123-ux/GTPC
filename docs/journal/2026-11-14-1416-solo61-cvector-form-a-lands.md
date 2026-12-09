# 2026-11-14: CVector's form A lands, with CBike::ProcessControl in the original's text (solo61)

**Done**
- Applied solo57's form-A tree (journal 2026-11-14-1327: Vector.h with MagnitudeSqr defined after the class, solo49's
  edits in Physical.cpp and Vehicle.cpp, the bracketed static-frames tests in Automobile.cpp and Bike.cpp, the bracket in
  LookForChatPartners) and read `line-diff.py 6b9250` (with line-diff-fixup) hunk by hunk. Between the function's start
  and line 914 the only hunk that's not layout is `!bSkipPhysics &&` (the rows lack it, but dropping it changes the
  frame); the rest are spacing, line joins and PC-only text.
- Measured the four tv numbers 6b9250's three diffs hang on (docs/symptoms/2026-11-14-1416-*) with the logging cl and
  probe brackets, then tried each place where our text differs from Android's.
- `CBike::ProcessControl` (6b9250) matches under form A with: zsrv's untagged bracket round MIN's second argument in the
  wheelie damping taken out (Android has none), the DWARF's wheelie-arm `float fSpeedMag = m_vecMoveSpeed.Magnitude();`
  at Android's place (unused: PC works the length out at both uses), FAKEMATCH #2345's unused locals down from 8 to 7,
  and `fFriction`'s factors in Android's order (the columns show it; same bytes).
- `LookForChatPartners` (66fda0) keeps solo57's `(ms_fChatRange * ms_fChatRange)`, now tagged FAKEMATCH #1766: libGTASA
  has no row for that side (it folds the product), so the rows allow the bracket but can't show it. Android's `i++`
  at the loop's end is 371 bytes off under form A as well.
- Gates on the final tree: `build.py` differs only in the PedGroup pad (5f8180 `AllocateDefaultTasks`, 9 bytes at
  +2e7); `try-func.py --all`: 1 failed, the same pad (every dual row reports `dual`); 451b70 under `dual.py` is
  cl 13 equivalent and VC10 2 bytes off Steam (+c7, two loads), as 2026-11-14-1034's table has it for main; `build.py --nonmatching --link-only` built.

**Learned**
- A bracket earlier passes added to match under the old header can be what blocks the new one: look for untagged
  ones first. A macro argument's bracket counts twice.
- A dead local's initialiser still counts its IL nodes for C2's numbering.
- `try-func.py --all` and `dual.py` refuse after a build that differs, even only in a pad. Building main first, then
  applying the change and running `--all` without building, gives the per-function check.

**Decided:** form A goes in as one `[pads flip]` PR. #2345 stays open and tagged (seven unused locals are left); its
static-frames bracket is gone. 66fda0's bracket is the one new tagged site.

**Next:** the maintainer re-tunes the PedGroup pad (5f8180). #2345's seven locals and 66fda0's node are what's left of
form A's workarounds.
