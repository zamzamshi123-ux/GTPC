# 2026-11-16: loc16, the last two-use locals and the reciprocal-constant audit

**Done (locals, inlcheck's leftovers):** `CObjectData::SetObjectData` (5a2d00) takes the DWARF's `CObjectInfo &info`
and Android's `IsDynamic()` test (its nIndex, pInfo and nCollisionSpecial locals go), `GetColModel(nModelIndex)` and the
DWARF's plain `m_fMass` store in the else block; `CTaskComplexExtinguishFires::CreateNextSubTask` (698110) loses pWeapon:
GetWeapon is inlined on the if's own line (551), and PC's null test is kept as `pPed->GetWeapon() && ...`. Tagged under
#2808 (Android's form measured and off): DisplayActualLight's PedLight (49dab0, switch 880 bytes), QuadBike::ProcessAI's
fRotUp/fRotFwd (6ce460, 389/293), AddWheelSpray's count (49fb30, 298). Backed, no change: ScanForBlockedNode's
fBoundRadius (66f4c0; inlcheck read the other overload's DWARF). PC-only blocks, not decidable: CFireManager::Update's
ToCam (53af00), RenderWater's Alpha (6ef650). Skipped (#2815's files or fm5's): 62e540, 6d2030, 59f840.

**Done (reciprocals):** cl 13 compiles `x / k` as `x * __real@(1/k)` for every constant tried (symptom 2026-11-16-0931).
Android's division now in PlaySound (4d86b0), CAESmoothFadeThread::Service (4eed10), GetFreqForPlayerEngineSound
(4f8070, six sites), GetTyreGrip and GetWetMultiplier (55e5e0, 55e600, the DWARF's wetMult local), RenderLineWithClipping
(6ff4f0) and four CCam functions (511b50, 50eb70, 50f970, 525e50; `(FOV / 80.0f)` and Android's `1.0f / 14.0f`).

**Not changed:** Process_M16_1stPerson (all four `FOV / 80.0f` turn the bump's product round), Process_AimWeapon
(held), CPickup::Update (457410, a held draft), and every other `* 0.5f`-like site, whose Android statement divides an
int, a CVector or not at all. Process_FollowPedWithMouse's `(FOV / 80.0f)` bracket is tagged under #1766: Android's
unbracketed form folds the constants. Sites: nearmiss/loc16.txt; scanner build/loc16/recscan.py.
