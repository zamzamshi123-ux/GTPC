# A getter against a member read is settled by a main-file row at the member's load column, not by a missing inlined record

Family: calls

**Symptom:** our text calls a one-load getter (`GetRwObject()`, `GetModelIndex()`) where libGTASA has no inlined-call
record for it, or reads the member where Android calls the getter. cl 13 gives the same bytes either way, and
[11-19-2311](2026-11-19-2311-libgtasas-inlined-call-records-name-the-helper-the-original-called-and-none-for-an-accessor-is-a-direct-read.md)
reads the missing record as "the original read the member". But clang also drops a getter's record when CSE leaves the
getter no code of its own (a second `GetModelIndex()`, `GetNormal()` on an element it already holds), so a missing
record of a pure getter proves nothing alone
([11-23-1130](2026-11-23-1130-an-accessor-whose-only-instruction-clang-reuses-leaves-no-inlined-record-so-its-absence-doesnt-rule-the-call-out.md),
fmp's case).

**Try:** read the row of the member's load in libGTASA (`tools/lines.py --cols`). A member read leaves the load in the
main file, at the member name's column. A getter moves the load into the header, onto the getter's own line, so a load
on a main-file row can't come from an inlined getter. wro (#3931, and its update after review) settled three sites this
way, all with the same bytes:

- `PhonePickUpCB` (453e40, phones.cpp:68 and 72): libGTASA's `ldr r0, [r0, #0x18]` loads are main-file rows 59:56 and
  62:57, the column right after `pCallBackPed->`, and the function has no GetRwObject record. An r15c splice of
  `pCallBackPed->m_pRwObject` gives both rows. `GetRwObject()` takes them away. So the member stays.
- `CBoat::Render` (6f0210, boat.cpp:629): the switch's `ldrsh.w r1, [r4, #0x26]` is the main-file row 595:9, with no
  record. The same function's skimmer test shows what the getter looks like: there the `ldrh r0, [r4, #0x26]` is
  `Core/Entity.h:239:40`, and there's a GetModelIndex record at 577. So `switch (m_nModelIndex)` stays.
- The coast-guard test in the same function (boat.cpp:719) is a switch. Its `ldrh` is the main-file row 694:9 and its
  compare is 694:2, at the keyword, which is the layout of the switch at 595 (595:2/595:9). The skimmer `if` at 577 has
  its compare at :5 instead. A switch's compare sits at the keyword and its load at the member, while `if (x == k)` puts
  both at the condition. wro first read 694 as undetermined and kept `if (GetModelIndex() == MODEL_COASTG)`. aud33
  (#3941) made it the one-case `switch (m_nModelIndex) { case MODEL_COASTG: ... }` that the row shows. A one-case switch
  is still a switch.

A missing record is still evidence for a store, which can't disappear under CSE. `CPed::ProcessEntityCollision`
(5e2530, Ped.cpp:1983): libGTASA's line 4055 has records for `GetPosition`, `operator*` and `operator-`, and none for
`CColPoint::SetPosition`. Our `SetPosition(...)` added one, so the steep-slope store is written out as
`aColPoints[nNoOfCollisions].m_vecPosition = ...`. The `GetNormal()` reads around it have only one record between
them, at 4050. The rest are CSE drops, so those reads stay undetermined.

`CTaskSimpleHoldEntity::DropEntity` (6930f0) was the lead left here, and lds19 (#3946) settled it by the columns. It
has no `SetMoveSpeed` records, though Android's text calls it twice, so the original wrote the stores out. libGTASA's
`strd`/`str` stores are main-file rows 1217:27 (depth 5) and 1243:26 (depth 4, pinned by 1244:11 and 1245:11), at
the `=`. In an r15c splice into Android's DropEntity, `pObj->m_vecMoveSpeed = CVector(0.0f, 0.0f, 0.0f);` gives both
columns, and its constructor folds away and leaves no record. Three member stores give 29/28 and extra rows. So the
CVector form landed with the same bytes (TaskSecondary.cpp:761 and 772).

Other column tests of the same kind: an array index's row that the original's line lacks means it called the getter
([11-14-1056](2026-11-14-1056-an-index-row-on-the-line-is-an-inline-getter-the-original-called.md)), and a missing
`CVector` constructor record is settled by the columns too
([11-21-0112](2026-11-21-0112-a-missing-inlined-cvector-constructor-record-doesnt-rule-out-the-constructor-the-columns-do.md)).

**gvm (#3933) ran the test over every accepted table** (`~/.cache/gtasa-pc/fm/gvm/scan2.py`). For each paired line,
it predicted the other spelling's columns and checked the load column against libGTASA's. gvm changed seven sites in
six functions, all with the same bytes, and checked each with an r15c one-line splice (`spl1.py`):

- `CDarkel::RegisterKillByPlayer` (43dcd0): `PedsKilledOfThisType[pKilledPed->m_nPedType]` became the member read. Row
  528 is [3 44], and :44 is the `ldr.w r1, [r4, #0x59c]` load, which the getter spelling loses (darkel.cpp:700). The
  dealer test went the other way, to `GetPedType()` (darkel.cpp:709). Its row 539 has only :6, and there's a
  GetPedType record.
- `if (pObj->m_pRwObject)` in `ProcessCommands1800To1899` (46d050, row 3696 [14 8]: the load at :14, the compare at
  :8; script10.cpp:2855) and in `CDummyObject::CDummyObject` (59ea20, row 22 [14 5]; DummyObject.cpp:17).
- `pTaskHold->m_pHoldEntity` in `CTaskSimpleHoldEntity::ProcessPed` (693c40, row 892; TaskSecondary.cpp:514), and
  `pWanted->m_WantedLevel` in `CTaskComplexCopInCar::CreateNextSubTask` (68fa50, row 2609 [16 7];
  TaskPolice.cpp:1580) and `CTaskComplexPolicePursuit::ControlSubTask` (690920, row 1067; TaskPolice.cpp:1940).

The load row sits at the member's name, after `p->`. So it falls on the condition's start only for an implicit-this read
(`m_nPedState` in a member function), where both spellings have a row there. gvm left those sites undetermined, as their
columns differ by two or three, which spacing could explain (Ped.cpp's GetPedState, Vehicle.cpp's GetGasPedal,
boat.cpp's GetStatus). Not every swap was byte-neutral. In `CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530),
libGTASA calls `GetPedIntelligence` at 1022 and 1219 and `GetWeaponLockOnTarget` at 1072, 1093, 1118 and 1203. With the
getter at either of the first two sites (1022, 1072), cl 13 is 1131 or 1151 bytes off from +20. With any of the other
four (1093, 1118, 1203, 1219) it is 6 bytes off at +56c, where a MagnitudeSqr's terms come out in another order. A
getter is one more inline symbol in C2's tables, and that can reorder the temporaries, which is the class of #3473's
`GetState` in `CGarage::Update`. So those six sites are tagged #3818 (TaskPlayer.cpp:865-1028). The two
`m_pPedIntelligence` reads are ruled out besides: libGTASA's DWARF declares the member protected
([11-21-0401](2026-11-21-0401-dw-at-accessibility-gives-the-access-section-of-a-declaration-nothing-defines.md)).

**After settling a site, re-run icl's miss and extra lists (rsw11, #3940).** A spelling that settles one site can leave
libGTASA's inlined-call record unpaired, because icl had matched the record to that site when it belongs to a
neighbouring line. After gvm's `if (pObj->m_pRwObject)`, libGTASA's only `CEntity::GetRwObject` record in that
command became an icl miss. Before, icl had paired it with the getter at 3696. The record belongs to 3702, the body of
the `RpAnimBlendClumpIsInitialized` test. Row 3702 has one column, :6, the call, and its argument's `ldreq r0, [r4,
#0x18]` is `Core/Entity.h:240:40`, the getter's own line. In a tab-indented r15c splice, the member spelling gives that
line two columns (the call and the load) and no record. `pObj->GetRwObject()` gives one column and puts the record on
the line. rsw11 landed it with the same bytes (script10.cpp:2855), so both spellings now sit in one command: the member
at 2855, 2857 and 2859, and the getter at 2858. The sweeps' `sum.py` doesn't count miss or extra records, so list them
separately ([11-23-1237's icl file](2026-11-23-1237-an-icl-miss-or-extra-record-is-a-helper-call-against-a-written-out-body-only-where-the-two-texts-differ-at-the-mapped-line-and-cl-13-gave-both-the-same-bytes-at-eleven-sites.md)).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a getter or
a member read is readable either way and needs no FAKEMATCH tag where libGTASA differs. The #3818 tags above are
history. The rows still say which one the original wrote.

**The other side: no load row, and line-0 rows on the repeated loads, mean the accessor (lds23, #4048).** A load
inside an inlined accessor gets no main-file row of its own, and its CSE'd copies get line-0 rows, while a direct
member read leaves a row at the member's column. `CBike::SetUpWheelColModel` (6b67e0) has the `vmul` at 4901:38, the
`Set` call at :30 and the sphere array's load at :12, but the front wheel scale's `vldr s0, [r0, #88]` sits under a
Vector.h row, with no Bike.cpp row at all. `CAutomobile::SetUpWheelColModel` (6a3060) loads the rear scale (`vldr s0,
[r6, #92]`) five times, each on a line-0 row (Automobile.cpp:0:9 and 0:10). With `pModelInfo->m_wheelScale` the
splice puts a load row at the member's column (Bike's :51 and :53), leaves an inlined-call residual, and misses
Automobile's five line-0 rows. `0.5f*pModelInfo->GetWheelScale(true)` (and `false` for the rear) gives every row,
line-0 row and inlined record of both functions, with the same bytes (Bike.cpp:2836, 2849; Automobile.cpp:1385). So
a line with only the operator's row and line-0 rows on its repeated loads used the accessor.
