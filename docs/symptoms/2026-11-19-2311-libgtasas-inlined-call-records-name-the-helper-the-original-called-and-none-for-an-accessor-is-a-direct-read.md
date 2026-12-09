# libGTASA's inlined-call records name the helper the original called, and none for an accessor is a direct read

Family: calls

**Symptom:** our text calls a helper or accessor where Android's reads a field, or the other way round
(`GetModelIndex()` against `m_nModelIndex`, `CMaths::Max` against `MAX`, `GetColModel()` reached two ways), and
cl 13 gives the same bytes for both, so the binary can't choose.

**Try:** compare the function's `DW_TAG_inlined_subroutine` records with libGTASA's: compile our text spliced into
Android's file with r15c and diff the callees as a multiset per function (`dwcmp --inlined`, inl2's isweep2.py,
inl's cmp.py). Count the callees whose call file is the unit's (ours under both our file's name and Android's), or
same-file statics show as false misses. inl and inl2 (#3479, #3478) compared about 7,100 functions (inl2: 4108 agree,
292 differ, 660 don't compile) and landed 80 with the same bytes:

- **A helper the record names.** `CModelInfo::GetColModel` at eight sites (BreakObject_c::Init 990/995, cargen
  639, ...), `CVector::operator/=` and `operator+=` in handy.cpp, `CGeneral::SetRandomSeed` for `srand`, `CMaths::Floor`
  for `floor`:

  ```cpp
  objPos.z += CModelInfo::GetColModel(pObj->GetModelIndex()).GetBoundBoxMin().z + 0.25f;
  ```
- **No record for an inline accessor we call** means the original read the member: 13 `m_nModelIndex` sites with no
  GetModelIndex record, `m_nPedType` with no GetPedType, `GetBoundSphere().m_fRadius` with no Get/SetBoundRadius, and
  `CPlayerPed::MakePlayerGroupDisappear`/`Reappear` with no SetIsVisible record:

  ```cpp
  -            pPed->SetIsVisible(false);
  +            pPed->m_nFlags.bIsVisible = false;
  ```
- **Macros leave no record; `CMaths::Max`/`Min` do.** `DoSoftGroundResistance` and `DoBurstAndSoftGroundRatios` have
  no Max record and took `MAX(0.2f, ...)`; `ControlButtonSprint` (5504, 5506) and `cBuoyancy::CalcBuoyancyForce` (354)
  have one and took `CMaths::Max`. cl gave the same bytes in all six but `CTaskSimpleUseGun::SetMoveAnim` (tagged
  #3473).

A missing record is evidence only against forms that would leave instructions of their own: a temporary's constructor
folded into an assignment (setpieces' `TryToGenerateCop*`) or a dead read leaves none, and so does a reference getter
([11-14-2039](2026-11-14-2039-a-reference-getter-leaves-no-inlined-entry-in-libgtasas-dwarf.md)). And PC's own object
can overrule it: TaskCarUtils.obj has `GetAnimSequences` out of line (4d1350), called only from
`SetAnimOffsetForEnterOrExitVehicle`, so PC's source called it there, though libGTASA inlines `GetAnimSequence(0)` five
times. Where cl needs the form the record contradicts, the passes tagged it (#3464, #3473): `SetEntryExitFlagWithIndex`
(GetSlot inlined, no GetEntryExit), `ReadStreamedScriptData` (ReadInt32FromScript at 516/530/544/564),
`TestLineAgainstWater` (CMaths::Abs at 1583), `ProcessControlInputs` (CMaths::Clamp at 8424).

**FromSubtract against `operator-`, and setters (hlp, #3718).** The records also decide between our
`v.FromSubtract(a, b)` and Android's `a - b`, and Android's text is often the wrong one there. hlp listed every
function where ours calls FromSubtract and Android writes `operator-` (`~/.cache/gtasa-pc/fm/hlp/bin/cmp.py`, direct
inlined records per function from nol5's `dw.pickle`). In all 9 functions libGTASA has FromSubtract inlined, so ours
stood as it was (ReactToGunAimedAt, the Flee tasks, IsVehicleInRange, FindNearestFire, WalkRoundObject,
SeekEntityAiming, AddPedAtAttractor and CTaskComplexMedicTreatInjuredPed::ControlSubTask). The line count backs it
too. A FromSubtract call is a statement of its own, so it takes a line between the vector's declaration and the next
statement. In ControlSubTask (65abf0), `vDiff` and `fDiffSqr` are two lines apart at both sites (605/607, 702/704),
which Android's one-line `CVector vDiff = vAmbulancePos - m_vTarget;` can't fit. hlp kept the FromSubtract and added
the DWARF's `const CVector &vAmbulancePos` reference (604, 701; TaskEmergencyServices.cpp:410, 478 on #3718's branch).

Inlined setters are a cheap lead the same way. Where libGTASA inlines `SetMoveSpeed` or `SetTurnSpeed` and ours
stores the member directly, the call usually gives the same bytes. CTrain::ProcessControl's derailed arm took
`SetTurnSpeed(-1.0f * m_vecTurnSpeed)` twice (inlined at 1331/1334; train.cpp:2045, 2048), and
StopPlayerMovingFromDirection took `SetMoveSpeed(Speed)` (891; gamelogic.cpp:618), all the same bytes. hlp's `gen.py`
lists every Set*/Get* inline the DWARF has and our body never calls (375 rows, mostly mobile code). Its function
ranges come from nol5's `an2.jsonl`, which was built on 69da535f8 and has drifted a few lines in some files
(pickups.cpp +6), so small functions give false hits: check each one by hand. A record can also contradict a form
cl needs. CFireManager::Update (53af00) inlines DotProduct and `CPlaceable::GetForward` at 250 and has no `Forward`
local, but Android's DotProduct in either operand order is 6 bytes off, so ours keeps its local and is tagged #3473
now.

**Accessors the records name, and counts that are only a lower bound (set, #3742).** Sweeping every matched cl 13
function for an accessor libGTASA inlines where ours reads the member or goes through another accessor gave the same
bytes at every site it changed:

- `CEntity::GetType() == ENTITY_TYPE_PED` where ours had `GetIsTypePed()`/`GetIsTypeVehicle()`: Events.cpp's
  GetSourceEntity/IsCriminalEvent, EventHandler.cpp's `ComputeVehicleDamageResponse` (4c2fc0; one `GetIsTypePed()`
  stays, as libGTASA records it there) and Fire.cpp's `CFire::Extinguish` (5393f0, Fire.cpp:378) and ProcessFire.
  Android's `switch (GetType())` is other code (Extinguish 23 bytes off at +2e, ComputeVehicleDamageResponse 502 at
  +30), so PC's if/else-if chains stay with GetType() in their tests; one GetType record per chain fits both.
- `CGeneral::GetRandomNumber()` for `rand()` where Android's text has `rand()`: the records overrule it
  (`CPhoneInfo::Update`, phones.cpp:339, 389; TaskPolice.cpp's KillCriminal and CopInCar).
- `CModelInfo::GetColModel(int)`/`GetBoundingBox(int)`, `CPhysical::GetMatrix()`, `GetTaskSecondaryAttack()`,
  `CPad::GetRightStickX/Y()` (on `Pads[0]`, as PC's GetPad is out of line), `CCamera::GetFading()`,
  `SetDesiredHeading`, `SetResponseTaskType`, `SetCarDoorLocks`, `SetUpAndDownInverted`.

The other way round, ours calling an accessor where libGTASA has fewer records is not evidence: clang drops the record
of a one-load getter whose load it reuses. Process_FollowCar_SA has `GetMatrix()` records at 4355 and 4358 only, and
the later reads of the same pointer have none. So the gaps where ours has more (`GetIsTypeVehicle` in 32 functions,
`CModelInfo::GetColModel(int)` in 29, mostly carctrl's repeated calls, `GetIsTypeObject` 18, `GetHeading` 14) are
leads, not findings. set re-measured TaskCarUtils' case above: `GetAnimSequence(0)` keeps
`SetAnimOffsetForEnterOrExitVehicle`'s (64f860) bytes but the unit stops emitting the 4d1350 copy the exe places from
it, so `GetAnimSequences()` stays (TaskCarUtils.cpp:789).

**What the records left after those sweeps show (inl, #3772).** inl screened every mapped cl 13 function's direct
inlined records (not nested in another inline) against our calls of the same short name, after expanding MIN/MAX/ABS.
Outside the accessors and maths, our counts now equal or exceed libGTASA's almost everywhere. The records that are
left mostly name a helper whose body we wrote out. Each of these landed with the same bytes:

- **A wrapper over a call we make directly.** CPedIntelligence's `FindTaskPrimaryByType` (taskallocator.cpp,
  69cc30), `FindTaskDefaultByType` (TaskCar.cpp, 63c770) and `AddTaskSecondaryAttack` (TaskFlee.cpp, 65ca90) wrap
  `GetTaskManager()` calls. handy.h's `GETATOMICFROMCLUMP` (CCutsceneObject::PreRender) and
  `GETANIMHIERARCHYFROMCLUMP` (CPedModelInfo::SetClump) wrap their out-of-line callees. `CVector2D::ConvertTo2D` took
  the place of the conversion constructor in CPlayerPed::ProcessControl.
- **A same-file function's body written out.** cl 13 inlines a non-inline function defined earlier in the same
  file, so calling it gives the written-out bytes. `CTimeCycle::InitForRestart` (5601f0) has a record for
  `StopExtraColour` (1588), and our two stores became `StopExtraColour(false);` (TimeCycle.cpp:388, with the callee at
  297). Android writes it out too, and the record overrules that. After merging definition reorders like #3765-#3767,
  redo whole-file try-func: which same-file functions come first can change.
- **A time helper.** `CTimer::GetTimeElapsedInMilliseconds()` gives the same bytes as a hand-written
  `(int32)(-1000.0f * (GetTimeStep() * 0.02f))` added to an int32. `CPlane::ProcessControl` (6c9260) has the record
  (323) and Android's text, and it took `m_fireTime -= CTimer::GetTimeElapsedInMilliseconds();` (Planes.cpp:261). Try
  the helper before you keep a written-out time expression.
- **A status test with no HasModelLoaded record.** A `CStreamingInfo::GetStatus` record and no `HasModelLoaded` record
  mean the original wrote the status test itself. `CStreaming::WeAreTryingToPhaseVehicleOut` (407f80, record 6472)
  took `ms_aInfoForModel[MI].GetStatus() == STRINFO_LOADED` (streaming.cpp:3662).

The same reading landed lds10's `cbrGetDayNightBalanceParam()` in `CPopCycle::UpdatePercentages` (record 786, with
CCustomBuildingRenderer's getter inlined inside it; PopCycle.cpp:16, 305). The record's helper came with Android's
include, and the file's stub class went. Four sites measured differently and kept RV notes: `CObject::Init`'s
`HasColModel` test (384, which makes 59f840 and four more Object functions differ), `CColAccel::addIPLEntity`'s two
`HasColModel`s (441), and WalkRoundObject's two `CreateRouteTask` records (2292, 2348).

**A missing record for a one-load getter needs the columns too (wro, #3931).** The "no record means a direct read"
bullet above holds only where the load's row agrees. clang drops a pure getter's record whenever CSE leaves it no code,
so a missing one is no evidence alone. The member read shows as a main-file row at the member's column. The getter moves
that load into the header. Where the row is at the condition's start either way, the choice is undetermined.
CBoat::Render's coast-guard test looked like that, but its compare at the keyword made it a one-case switch on the
member (aud33, #3941;
[11-23-1237](2026-11-23-1237-a-getter-against-a-member-read-is-settled-by-a-main-file-row-at-the-members-load-column-not-by-a-missing-inlined-record.md)).
A store's missing record, such as `SetPosition` or `SetMoveSpeed`, is still evidence. wro's sweep of the `miss` and
`extra` records, and the 11 byte-neutral swaps, are in
[11-23-1237](2026-11-23-1237-an-icl-miss-or-extra-record-is-a-helper-call-against-a-written-out-body-only-where-the-two-texts-differ-at-the-mapped-line-and-cl-13-gave-both-the-same-bytes-at-eleven-sites.md).
