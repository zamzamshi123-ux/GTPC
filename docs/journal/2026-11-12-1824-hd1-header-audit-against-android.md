# 2026-11-12: hd1, src/Game headers audited against Android's

## Done

A script (kept in hd1's scratch folder, not committed) parsed every header in `src/Game` that has a same-named header in
`../gtasa-android/src` (351 of 357; Audio skipped) and compared, function by function and member by member, the return
type, parameter types, `const`, `static`, inline body and member type, after folding type aliases (`Int16`/`int16`/`short`,
`Bool8`/`bool8`/`uint8`, `GxtChar`/`char`), parameter names, outer parentheses and enum constants against their values.
That left 175 body, 79 return-type, 168 parameter, 228 member-type and 146 inline-or-not differences. Most parameter and
member ones are platform ones (`u_native`, PC's keyboard `CPad`, array sizes written as numbers, `std::vector` against
`SArray`) and were not tested. Most body differences already carry a comment with the asm evidence for PC's form.

Each tested difference was changed to Android's form on its own, every recorded function (drafts with `/DNONMATCHING`)
compiled and compared with the original, and the result compared with main's: bytes that differ and an edit distance on
the instructions. 63 were tested.

**Kept** (on main: all four gates pass; no recorded function changes but one draft, so no pad flips):

| Difference | PC was | Now (Android's) | Effect |
|---|---|---|---|
| `CCullZones` getters (12), zonecull.h:72-83 / Android zonecull.h:99-110 | `Bool8` | `bool` | draft `CCamera::CamControl` (527fa0) closer: edits 2086 to 2059 (differing bytes 12024 to 12177); the getters themselves match either way |
| `CStreaming::IsVeryBusy`, Streaming.h:147 (at 4232c9e1c) | `Bool8` | `bool` | none |
| `CPed::CanBeDeleted`, `CanBeDeletedEvenInVehicle`, Ped.h:419-420 (at 4232c9e1c) | `bool` | `Bool8` | none |
| `CPlayerPed::CanPlayerStartMission`, PlayerPed.h:94 (at 4232c9e1c) | `bool` | `Bool8` | none |
| `CVehicle::CanBeDeleted`, Vehicle.h:450 (at 4232c9e1c) | `bool` | `Bool8` | none |
| `CBaseModelInfo::GetDynamicIndex`, BaseModelInfo.h:144 (at 4232c9e1c) | `int16` | `int32` | none |
| `CVehicleModelInfo::GetHandlingId`, VehicleModelInfo.h:197 (at 4232c9e1c) | `int16` | `int32` | none |
| `CIplStore::IsIgnored`, IplStore.h:45 (at 4232c9e1c) | one expression | the `IplDef *` local | none |
| `RpGeometryGet2dEffect`, 2DEffect.h:424 | `uint8 *` local | `C2dEffect *` local | none |
| `CTaskSimpleHoldEntity::Clone`, TaskSecondary.h:45 | two returns | one `pClone` | none |
| `CTaskTimer::AddTime`, TaskTimer.h:27 | `m_iDuration +=` | `Set(now, extra)` | none (nothing uses it) |
| `CRoadBlocks::bGenerateDynamicRoadBlocks`, roadblocks.h:26 (at 4232c9e1c) | `bool8` | `bool` | none |
| `CCamera::m_FadeTargetIsSplashScreen`, Camera.h:506 (at 4232c9e1c) | `bool8` | `bool` | none |
| `CStats::PedsKilledOfThisType`, Stats.h:417 (at 4232c9e1c) | `Int32` | `UInt32` | none |
| `CTimeCycle::m_CurrentStoredValue`, TimeCycle.h:152 | `int32` | `UInt32` | none |
| `CControllerConfig::m_uiActionInitiator`, controllerconfig.h:207 (at 4232c9e1c) | `Int32` | `UInt32` | none |
| `CPedGroups::ms_activeGroups`, PedGroup.h:353 (at 4232c9e1c) | `bool8` | `bool` | none |

The return and static types are in the decorated names, so the rows in `config/matched/` and `config/aliases/` were
renamed with them (docs/symptoms/2026-11-12-1824).

**Reverted, as each breaks matched functions** (the functions it broke in brackets). PC's form is what the asm shows in
every one: these are where Android's form differs from this binary's, for the maintainer to judge as Android issues.

- Uncommented in PC's header: `CColPoint::SetPosition` (55a780 64e500 6504c0) and `SetNormal` (541ed0 5483d0 55a780
  6a45c0) as three member stores; `CPhysical::SetCentreOfMass` the same (55a780 5a2cb0 5a2d00 5f8180 6a8580);
  `CEntryInfoNode`'s constructor in Android's store order (542140 542560 544a30); `CPlaceable::GetRight` (41cc70 517130
  5f1500 60ba80 664770 6958f0) and `GetForward` (13, from 41ccb0 to 72b630) as `?:`; `CEventHandlerHistory`'s constructor
  as assignments (4b7e60 4c3e80 4c4220); `CRect::DoesIntersect` as one `&&` return (8, 4042d0 to 5f8180);
  `CAtomicModelInfo::GetIsUpgrade` with `!= 0` (49cc40); `CVehicleModelInfo::GetFlag` with `!= 0` (4073a0) and
  `IsCompDamageModelAvailable` with `!= 0` (6a0720); `CCheat::ClearVehiclePopulationCheats` testing the exception first
  (439a10); `CTaskSimpleFight::GetHitFallFlagSet` with `!= 0` (4abdc0); `CTaskSimpleUninterruptable::MakeAbortable`
  without `?:` (43e390); `CTaskComplexSequence::SetCanBeEmptied` with `b` first (463610); `CTaskComplexSignalAtPed::Clone`
  passing 0 (662140); `CTaskComplexBeCop::Clone` with `?:` (499440); `CTaskComplexSeekEntity::SetTargetRadius` with the
  member first (4bc470 6955d0); `CLinkList::InsertSorted` with an early return (733910); `CEntity::TreatAsPlayerForCollisions`
  reading `m_info.nStatus` without `?:` (541f70); `CEntity::IsInCurrentArea` without `?:` (407000).
- Return types: `CVisibilityPlugins::Insert*` (7) as `bool` (733d10 to 734570, the functions themselves);
  `CPedIntelligence::AreFriends` as `bool` (66aed0); `CPhoneInfo::IsMessageBeingDisplayed` (4541c0),
  `CGangWars::CanPlayerStartAGangWarHere` (443f80), `CGameLogic::IsPlayerUse2PlayerControls` (442020) and
  `CPed::PedIsInvolvedInConversation` (43ab90) as `bool`; `CVehicle::UsesSiren` as `Bool8` (6d8470).
- Members: `CEventKnockOffBike`'s bits as `uint8` (4afdd0 4b7590); `CTaskSimpleAnim`'s seven bits as `uint8` (4abd40
  61b6d0 61b770 61b810 61b890 61b980 66d300); `CTaskComplexPlayHandSignalAnim`'s as `uint8` (61b2f0); `CText::LanguageCode`
  as `Char` (69f750); `CWaterTriangle`'s and `CWaterQuad`'s bits as `UInt16` broke nothing but took the 6e7d40 and 6e7ef0
  drafts further (edits 41 to 47, 127 to 128), so they stay.
- Commented in PC's header, tested to check the comments: `IsSphereVisible2d` (720f00), `IsInArea` (407020 4094b0),
  `IsMIMagnet` (59f050), `CanPedDriveCars` (610d30), `CVector2D::Normalise` (5), `CTaskComplexSequence::Contains`
  (41bf10), `GetIsAnimPlaying` (667990), `CTrailer::NoSupportRequired` (6e0050), the three `CVehicleAnimGroup` flag
  getters (6), `WeaponGroupSharesAmmo` (3), `GetFrontSeatPosn` (73ec40), `CPool::GetIsFree` (28), `CPool::GetIndex` (27),
  `CVehicle::SetEngineOn` (7). Every comment held.

## Learned

- Of the differences with no comment in PC's header, none that changes code is a silent drift: each one either breaks a
  matched copy or changes nothing. The drifts that cost drafts bytes were already found and fixed (#2000, #2024, #1957).
- Return types of out-of-line functions are mostly neutral in their own bytes, but they still decide callers:
  the `CCullZones` getters as `bool` bring the `CCamera::CamControl` draft 27 instructions closer.
- The comparison, without a full build per change: compile every recorded source (matching and `/DNONMATCHING`), and
  reuse main's comparison for any object whose sections are the same as main's. Most header changes take 10 s to 4 min.

## FAKEMATCH candidates

None new. The `? true : false` getters (`IsInCurrentArea`, `TreatAsPlayerForCollisions`, `GetFlag`, `GetHitFallFlagSet`,
`MakeAbortable`) are needed by matched functions, and the project already treats that form as the natural one (#1957).

## Next

The 146 inline-or-declared differences (mostly `Clone`/`GetTaskType` declared here and defined in the .cpp, where this
binary has them out of line) and the platform parameter differences weren't tested.
