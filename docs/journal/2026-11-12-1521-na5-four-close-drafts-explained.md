# na5: four close drafts, what cl does in each

**Done.** No code changes: what was tried on `CDarkel::DrawMessages` (43cec0, 3 bytes), `CCurves::CalcCurvePoint`
(43c900, 11), `CStuckCarCheck::Process` (465680, 48) and `cTransmission::CalculateDriveAcceleration` (6d05e0) is in
their draft comments, and two mechanisms are written up. (SetBreakInfo and FindSplinePathPositionFloat, from the same
list, matched in #2013 and #2022.)

**Learned.**

- CStuckCarCheck::Process: cl copies a returned vector loads-first only when the destination's address never reaches
  unknown code, and it reads the bodies of functions defined earlier in the file to decide that
  (docs/symptoms/2026-11-12-1520-a-returned-vector-is-copied-load-all-first-only-into-a-local-that-doesnt-escape.md).
  The draft's NewCoords goes to AttemptToWarpVehicle, which hands it to Camera.cpp's IsSphereVisible, as the
  original's does, so how the original's compile got the free order is still open.
- CalculateDriveAcceleration: the original's `mov [esp + 30h], 3f800000h; fld [esp + 30h]` is a stack home for fMult,
  which a declaration initialiser gives, but hoisted ahead of the gear test rather than in two of its branches
  (docs/symptoms/2026-11-12-1520-a-float-initialised-at-its-declaration-gets-a-memory-home.md).
- CalcCurvePoint: the two swaps are the call's deferred `add esp, 10h` and the load of resultCoor's pointer, placed by
  the scheduler. A scratch file holding only this function gives the same two swaps, so the cause is in its own source,
  but ~60 forms of the last arm (operand orders, leaf parentheses, zero stores, declaration orders) stay at 11 or worse.
- DrawMessages: parentheses round each of the HUD block's 51 leaves and five HUD_Y spellings left the push ecx/faddp
  swap. HUD_Y's own parentheses round its argument are needed, or cl factors the kills sum (236 bytes).

**Tools.** A variant runner (apply a list of text substitutions, run try-func, restore) and scratch compiles through
tools/logging-cl.py with `/FAs` were enough for all of this; they stay in the scratchpad.

**Next.** CStuckCarCheck: what about the original's AttemptToWarpVehicle or IsSphereVisible's declaration lets cl
treat NewCoords as not escaping. CalculateDriveAcceleration: a form that keeps fMult's home but assigns it in the
branches.
