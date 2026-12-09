# 2026-11-12: CRope::Update, ScanWorld, GenericSave and Resolutions unchanged (na13)

The rest of na13's six after RestoreWithJumpCut (#2042) and Process_DW_PlaneCam1. None of them matches; their comments
gain what was tried.

- `CRope::Update` (557530, 70 bytes): one or two stores to distinct globals after the loop leave all four spots alone,
  so it isn't the function-wide count of docs/symptoms/2026-11-12-1543. In `DotPr * Diff` the original loads DotPr
  first for z and y and Diff first for x, so no one operand order in the source gives it.
- `CRenderer::ScanWorld` (554fe0, 147): the second call's pushes. Android's `frustumPoints[5] = CVector(...)` without
  the cast is the same code, as are 1 to 5 global stores near the top and two other forms of the gbCameraStill test (one
  204 bytes off). A scratch copy of the function shows the pushes' place moving with statements well before the first
  call, and not with symbol numbers: docs/symptoms/2026-11-12-1637. The same kind of spot is left in
  Process_DW_PlaneCam1 and PlaneCam2.
- `CGenericGameStorage::GenericSave` (5d13e0, 200): the original cross-jumps the final failure into the loop's shared
  CloseFile copy and leaves ms_bFailed's whole; ours does it the other way. `!ms_bFailed` in the loop's condition is
  382 to 393 bytes off, a do-while 163 but no longer inlining CloseFile in the exits.
- `Resolutions` (745920, 222): not tried. The original reads the window from ebx, which it never sets, so its callers
  pass it in a register. cl 13 at /O2 doesn't do that for a static function.

**Learned:** docs/symptoms/2026-11-12-1637: where a call's pushes go among the float stores before it moves with
code ahead of the call before that one.

**Next:** the push-scheduling spots (ScanWorld, PlaneCam1, PlaneCam2) are probably one mechanism. A scratch file that
reproduces the original's place for the pushes, with the statement that moves them, would explain all three.
