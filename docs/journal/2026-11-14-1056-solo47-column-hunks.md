# 2026-11-14: solo47, the column hunks of solo43's 55

**Done**
- Re-ran tools/line-diff-fixup.py on the 25 of solo43's 55 that nobody else held (zsrv's, solo46's, SalihOPP's,
  zyqvolt's and the pinned Camera.cpp ones skipped), on main after #2435, and read the `col` and `shift` hunks off the
  lines the fixup didn't edit: where our line's column shape differs from the original's and Android's line has the
  original's (scripts in the scratchpad's solo47/leads.py and shifts.py), and the `shift`s with 3 or more characters
  ahead of the code. Most were spacing, folded continuation lines, is_stmt flags or mispairings.
- Kept, each measured with cl 13:
  - `CBike::ProcessControl` (6b9250, matched): `GetLine(i)` for `m_pLineArray[i]` on six lines, and
    `fAdhesiveScalar * GetAdhesiveLimit(...)` on three: still matches (symptom 2026-11-14-1056).
  - `CQuadBike::ProcessControl` (6cdcc0, matched): the DWARF's TurnResistance and TurnOffset (line 160) for the turn
    forces, in place of our vecForce, which lets the second offset use GetMatrix() as Android does, and no fTemp in the
    wheelie's MIN (#2387's row): still matches. line-diff similarity 0.95 -> 0.995.
  - `CRope::Update` (557530, draft): `-= CTimer::GetTimeStep() * PadPosition * 0.00001f`, the original's operand
    order; the same 58 bytes. The `fsubr` and the positive constant say `-=` where Android has `+= ... * -0.00001f`.
  - `CTaskComplexProstituteSolicit::ControlSubTask` (6669d0, draft): `TheCamera.WhoIsInControlOfTheCamera ==
    SCRIPT_CAM_CONTROL` for `*(int *)((uint8 *)&TheCamera + 0xb0) == 1`; the same 891 bytes.
  - `CRenderer::ScanWorld` (554fe0, draft): the four `frustumPoints[n] = CVector(...)` without `*(CVector *)&`; the same
    147 bytes.
- Tagged FAKEMATCH #2443: ProcessColModels' (4185c0) disk counter `k` (the DWARF has none; `i` turns an fadd's operands,
  16 bytes) and CBike::ProcessControl's split `vecOrigMoveSpeed` (one line in the original; 9 bytes).
- Tried and dropped: 6669d0's `fForceVal = fRand * fForceVal;` line (64 -> 81 in rank-drafts), 40c6b0's DWARF
  `pHasLoaded` (105 -> 173; the original keeps `index * 20` in ebx, an offset, not a pointer), CDoor::Process without its
  tagged fAngle (204 bytes, either condition form), CTrain::ProcessControl's WheelHeight in Android's form and its
  front-track `while` in Android's order (both 2000+ bytes: the bytes say ours).

**Learned**
- A line whose only extra column is at an array index is a getter the original called (symptom file).
- Two declarations that exist only to turn an operand order hid behind spacing hunks; a `shift` of the length of a type
  name (`CVector `) or a declaration (`int32 k = 0` against `i = 0`) is worth trying.

**Next**
- 6b9250's `fSteerLimitNotSkid` (#2155) and 4185c0's `k` are the same kind of operand-order count; #2443 has what was
  tried.
