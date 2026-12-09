# A select's row and column give its source shape: ternary, if/else (braced or not), init-then-if or switch

Family: flow

**Symptom:** cl 13 gives the same bytes for a ternary and an if/else (ours, Android's or both), so the binary can't
say which the original had. In libGTASA, clang (r15c) has folded the choice into a select (an IT-block `mov`/`vmov`
or a conditional store), and you want to know which text that select came from.

**Try:** read the select's row (`lines.py --cols`) and match it against what r15c gives each shape. lds9 (#3723)
found the return case, and sel (#3732) tested the rest on small cases (`fm/sel/toy/`) and in every splice it made:

| source shape | where r15c puts the select |
|---|---|
| `x = c ? A : B;` (a member) | the condition's column, plus a store at the `=` |
| `if (c) x = A; else x = B;` (a member), braced or not | the select and the store both at the `if`'s condition column |
| a local, `if (c) y = A; else y = B;` | the TRUE arm's line (unbraced), or that arm's closing `}` (braced, float) |
| `return c ? A : B;` | the condition's column |
| `if (c) { return A; } else { return B; }` | the TRUE arm's `return` row, at the `return` keyword's column |
| `y = B; if (c) y = A;` (a local) | the `if`'s condition column |
| `y = B; switch (c) { case K: y = A; break; }` | the `switch` statement's column |
| a local, `if (c) n = w - 2; else n = w + 2;` (both arms computed from another value) | the `if`'s condition column, not the arm |
| a local, `if (d) y = K1;` (dead) then `if (c) y = K2; else y = K3;` | the second `if`'s condition column (an empty first `if` leaves it on the arm) |
| a pointer local, braced, `if (p == NULL) { y = q; } else { y = p; }` | the TRUE arm's closing `}`; with the non-NULL test first there's no select row at all |
| `switch (c) { case K: y = A; break; default: y = B; break; }` | the `case`'s statement depth (one deeper than the `switch`) |
| `return (p) ? A : B;` or `return ( p == q ) ? ...` | the bracket's column, with the pointer's load at its own |
| `x += (c ? A : B);` | `c`'s column (the bracket + 1) |
| `x += (c) ? A : B;` | the bracket's column |
| `x = MIN(A, B);` (a macro) | every instruction of the expression (add, compare, select) at the macro's column |

So braces show in the rows: a braced if/else inside an `if` arm puts the select 4 lines below the outer test (`{`,
`if (bTop)`, `{`, `return`), where a ternary return would sit on the line after the test, at the `?` expression's
column. `CQuadTreeNode::FindSector(const CRect &)` (5525a0) has its selects at libGTASA's QuadTree.cpp:278:4 and
289:4, four lines after the tests at 274 and 285, at depth 3. Only braced nested if-returns give that, and they landed
with the same bytes (QuadTree.cpp:171-194). The `CVector2D` overload (552640) has 330:4 and 341:4 after the test at
326, and the brace at 348:1; the ternary, the unbraced if/else and a `!bTop` test each miss those rows, and the braced
form reproduces all of them. sel's eight functions all landed with the same bytes:

- `CGameLogic::SetUpSkip` (4423c0, gamelogic.cpp:1090): select and store at 1665:6, the if's condition column, braced;
- `CAERadioTrackManager::CheckForPause` (4ea590, AERadioTrackManager.cpp:1546): 3383:6, unbraced (an else-if 8 lines
  on rules out braces, which give +10);
- `CEntryExitManager::Update` (440d10, entryexits.cpp:1288): an if/else nested in a new block, 412:7;
- `CTaskSimpleGangDriveBy::PlayerTarget` (621960, TaskAttack.cpp:4242-4264): four unbraced if/elses at 8395, 8402, 8409
  and 8416, column 8, which is how Android writes its AI twin (Android's TaskAttack.cpp:5855ff);
- `CWeaponInfo::GetWeaponReloadTime` (743d70, WeaponInfo.cpp:102): the TRUE arm's return at 201:4;
- `CBmx::ProcessDrivingAnims` (6bfb50), `CBmx::PreRender` (6c0810, Bmx.cpp:600) and `CBike::PreRender` (6bd090,
  Bike.cpp:2112): a local's select on the TRUE arm's line.

A select at a bare statement column is a switch, as it was for an if-converted return
([11-14-0403](2026-11-14-0403-a-select-whose-row-is-at-a-keyword-column-is-a-switch.md)). `CDarkel::StartFrenzy`
(43d3b0) has `RealWeaponType`'s select at 718:2, and only `RealWeaponType = Arg; switch (Arg) { case
WEAPONTYPE_UZI_DRIVEBY: ...; break; }` reproduces it. That form gives other bytes under cl (43d3b0 differs, 9 bytes at +13,
with or without a `default:`), so darkel.cpp keeps the ternary with a plain RV note. Read the column against the line's
real indentation: splice tab-indented candidates
([11-19-2311](2026-11-19-2311-the-splice-test-compiles-one-candidate-at-a-time-in-androids-file-and-reads-code-rows-and-dwarf.md)).

**The rows added since (sel2 #3747, sel3 #3755).** Each was a splice that reproduced libGTASA's rows and a whole-file
try-func with the same bytes; the ternary gave another column, or other clang code, every time:

- `CAutomobile::UpdateWheelMatrix` (6aa290): `nOppositeWheel`'s computed arms, select at 7079:6, the `if`'s condition
  (Automobile.cpp:4093-4094; the rows can't tell it from `= nWheelNumber;` then `-= 2`/`+= 2`, which gives the same
  code); and `fAckermanSteer` as `else { if (fRhsWheel < 0.0f) ... else ... }` (6994:4, the true arm at depth 3;
  Automobile.cpp:4002-4008), which renamed two statics' data rows
  ([11-16-2352](2026-11-16-2352-a-new-block-renumbers-a-functions-static-locals-and-only-the-full-link-sees-it.md));
- `CAEWeaponAudioEntity::WeaponReload` (503690): all seven selects at column 5, an if/else's true arm at depth 4 with the
  cases at depth 2; `CCarCtrl::CreateConvoy` (42c740, carctrl.cpp:9693): `if (rand <= 50) 2; else 3;` at 12989:3
  (`rand > 50` gives other clang code); `CVisibilityPlugins::RenderWeaponPedsForPC` (732f30, VisibilityPlugins.cpp:228):
  an unbraced if/else, the select on the true arm at 574:4, one deeper than the statements at 578:16/579:18, which
  renumbered the statics below it too;
- `CAECollisionAudioEntity::ReportBulletHit` (4dbdf0, AECollisionAudioEntity.cpp:1081): `switch (GetVehicleType())
  { case VEHICLE_TYPE_BMX: ...; break; default: ...; break; }` at 294:5, four lines below the switch;
- `CTaskSimpleBeHit::StartAnim` (620910): the select at 4821:11 is an `if(` at depth 7 inside `switch (m_eHitZone)`
  (4797:4/:11) and `switch (m_nDirn)` (4808:6/:13); the nested-switch splice gave all three columns;
- `Fx_c::AddWheelSpray`/`Sand`/`Dust` (49fb30, 4a0610, 4a09c0; fx.cpp:441, 675, 766) and
  `CAudioEngine::ServiceLoadingTune` (5078a0, AudioEngine.cpp:98): `MIN` at one column
  ([11-21-2238](2026-11-21-2238-an-add-a-compare-and-a-select-all-at-one-column-are-a-min-macro-not-a-ternary.md));
- `CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530, TaskPlayer.cpp:1024-1029): GetSprint in an `if(` at
  1210:13 and the select at the next `if`'s condition, 1212:7, which only a store in the first `if` gives. That store
  is dead, so its value is in neither binary and is tagged
  ([11-21-2238](2026-11-21-2238-a-dead-stores-value-that-both-compilers-drop-is-invented-even-where-the-rows-back-the-store.md));
- `CAutomobile::FireTruckControl` (729b60, watercannon.cpp:425, 546): selects at 569:25 and 706:13, one column after
  the bracket, so the bracket goes round the whole ternary (round the condition it gives :24);
- `WaterCreatureManager_c::TryToExitGroup` (6e45b0, WaterCreatures.cpp:440): select at 709:2, the closing brace of the
  `m_pLeader == NULL` arm four lines after the test (705:22); ours before, Android's and the unbraced form give no row;
- `CStreaming::DeleteLeastUsedEntityRwObject` (409760, streaming.cpp:2041): `if (pLod) distV = ...; else distV = ...;`
  at 4221:7 with no copy row (Android's `if (!pLod) pLod = pEntity;` adds one at +3); `ConvertBufferToObject` (40c6b0,
  streaming.cpp:1085): a braced inner `SetAlpha` if/else, 1989:8; `CRadar::Draw3dMarkers` (585bf0, Radar.cpp:1366):
  `vecPos.z += fVehicleTop * k + fArrowSize;` in each arm, 1646:12 with no arithmetic row (braces undetermined).

`CEventPedEnteredMyVehicle::AffectsPed` (4aec00) and `CVehicle::IsDriver` (6d1c40) show the bracket rule the other way:
their selects sit at a bracket ahead of the pointer's load (:9 before :11, :12 before :14), which our text already
had. `CGangWars::CreateAttackWave`
(444810) is still a lead: 898:10 is a ternary's condition at depth 2, but every r15c splice (ternary, bracketed,
if/else, init+if) puts the select on line 0.
