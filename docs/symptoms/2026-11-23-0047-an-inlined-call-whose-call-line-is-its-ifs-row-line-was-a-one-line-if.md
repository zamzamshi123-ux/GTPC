# An inlined call whose call line is its `if`'s row line was a one-line `if`

Family: flow

**Symptom:** icl's kit reports an `anchor` mismatch
([11-22-2235](2026-11-22-2235-libgtasas-inlined-call-lines-place-statements-line-diff-cant-and-icls-kit-compares-them-for-every-function.md)):
an inline the `if` guards (`SetStatus`, `SetSpeed`, `SetBlendDelta`, `Update`) has its `DW_AT_call_line` on the line of
the `if`'s test, where ours has it on the next line, as Allman's
`if (pVehicle->GetStatus() != STATUS_GHOST)` / `pVehicle->SetStatus(STATUS_PHYSICS);`.

**Try:** write the `if` and its statement on one line. icl2 (#3852) spliced each (`~/.cache/gtasa-pc/fm/icl2/kit/`,
`icmp.py` compares a spliced object's call lines with libGTASA's) and landed 28 with the same bytes: carai.cpp's
GetCarToGoToCoors, its StraightLine, Accurate and Racing forms, MakeWayForCarWithSiren and UpdateCarAI (`if
(pVehicle->GetStatus() != STATUS_GHOST) pVehicle->SetStatus(STATUS_PHYSICS);`, carai.cpp:237, 265, 290 among them, rows
1484, 1522, 1556, 1595, 2248, 951, 971), CCarCtrl's two heli steers (`CMaths::Max` on the if's row 11428/11499),
CGarages::SetTargetCarForMissionGarage, CPickups::Update, CRope::PickUpObject, eight `if (pX) pX->SetSpeed(..);` in
CPlayerPed::SetRealMoveAnim (1646-1649, 1654-1657), CTaskComplex::SetSubTask, four in
CTaskSimpleFight::SetPlayerMoveAnim, CTaskSimpleClimb::ProcessPed, and CBulletTraces/CMotionBlurStreaks::Update. It is
the commonest anchor kind. clang's CSE can drop a record (MakeWayForCarWithSiren's GetStatus at 2248, SetRealMoveAnim's
1649 `pSprint` SetSpeed): there the `if`'s own rows on the call's line show the same thing.
