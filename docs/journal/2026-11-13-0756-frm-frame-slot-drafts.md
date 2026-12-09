# Frame-slot drafts with the frame log (frm)

The stack-slot rows of the draft triage, worked with the frame log (`frame var` lines, tools/frame-model.py).

- `CWorld::TestSphereAgainstSectorList` (566140) matches: one `if (NumCols || ...)` for its two `return pEntity` blocks
  takes a `~CMatrix` reference off OurMat, and the sorted frame comes out the original's.
- `CGroupEventHandler::ComputeResponseLeaderEnteredCar` (5f8900): `if (Count() == 1 && a && b) bForceFront = true;`
  gives every slot (251 -> 221 bytes, nearly all call targets). What's left is the call order of a `!=` in one inlined
  SetTask copy (symptom 2026-11-13-*-a-compares-two-calls-are-ordered-by-cl).
- `CVehicleModelInfo::CreateInstance` (4c9680): Android's if/else gives the slots; the two RpClumpGetFrame copies get
  ecx and edx, which aren't colour ranges, so nothing merges them. Eight more forms tried, none better.
- `CAutomobile::ProcessBuoyancy` (6a8c00): the GetSpeed result's `$T` is in every address-taken variable's live list.
- `sub_70fae0`: vecOrigin/vecTip are the extra slot; in a block of their own the frame is 12 bytes too small.
- `CPointLights::GenerateLightsAffectingObject` (6ffbb0) and `GeneratePedCreationCoors` (44e790) had already matched
  (#2166). No other close draft is off only in stack offsets: 5ea220 (two swapped operands) was claimed in the last 6
  hours, 4a1940 matches.

Helpers (in the worktree's build/frm, not committed): var.py runs text variants through try-func; fsearch.py scores
liveness changes in a frame-model log against the original's offsets.
