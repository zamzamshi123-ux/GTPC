# 2026-11-14: clangcol, line-table columns on four operand-order drafts

The SIXTH PASS's W1 (solo9's r15c clang on candidate lines, compared by column with libGTASA.so's line table) on the
drafts whose notes say no count fixes their operand order. None matched; each comment now records the original's form.

## Looked at, not changed

- 5ea220 `CPedAttractorManager::IsApproachable` (2 bytes, kept): the original is `d = -DotProduct(n, vv)`,
  `fDist = DotProduct(n,vPedPos) + d`, `fDot = DotProduct(w, n)` (the inline's v1 has w's address; symptom
  2026-11-14-0420) and `WANDER_PATH_CLEAR == IsWanderPathClear(...)`. That text is 15 bytes: fDot right, fDist summed
  z, y, x. One or two front-end symbols ahead of fDist (or two C2 temporaries) fix fDist and swap fDot's x and z
  (4 bytes); 96 combinations give only 15 or 4.
- 557530 `CRope::Update` (58): Diff is built in one line by operator- as ours; DotPr is `DotProduct(Diff, WeightSpeed)`
  (74 here), so #454's tag form isn't the original's.
- 5f5a30 `CPedGeometryAnalyser::GetIsLineOfSightClear` (16): the columns confirm our DotProduct forms, normals[i] as v2,
  and t recomputing the dot product (`-f1 / fDot` would put the divide at another column).
- 41da30 `CCarAI::UpdateCarAI` (139): the Sqrt distances are written out like ours, operator by operator.

## Helpers

- `/home/owner/.cache/gtasa-pc/helpers/clangcol/`: `cc.py` (compiles a fragment with r15c clang at the original's line
  numbers after a prelude of minimal classes), `rows.py` (one function's rows from a .o without elftools), the preludes
  and fragments for PedAttractor and PedGeometryAnalyser, and `pc/*.py` variant lists for helpers/tvscan/lv.py.
