# r15c keeps Android's nested blocks, so a DWARF function-scope local with depth-1 rows is a flat early return

Family: flow

**Symptom:** ours (and Android's) has the body inside `if (p) { ... }` or an `if`/`else` chain, with locals declared in
the blocks, and libGTASA's DWARF has those locals directly under the subprogram. It looks like a scope detail clang
might have dropped.

**Try:** compile Android's file unmodified with r15c and compare scopes first (`dwcmp --scopes`). nst2 (#3630) did that
for the 44 functions dmp2 had flagged: in 38 r15c kept Android's block, so libGTASA's function scope is evidence of
another structure, and in 6 Android's text already gave libGTASA's scopes (dmp2's text parser had over-flagged them).
Then read the rows' depth: the tests and the statements after them at depth 1 mean the original returned early and went
on flat. `CPlayerRelationshipRecorder::RecordRelationshipWithPlayer` (PlayerRelationships.cpp, dmp2 #3625): Android's
nested text gives three lexical blocks libGTASA lacks, and this gives its code and every scope:

```cpp
    const CTask *pTaskActive = pPed->GetPedIntelligence()->GetTaskActive();
    if (pTaskActive == NULL)
        return;

    bool bIsKillPedTask = false;
    bool bIsKillPlayerTask = false;
    CTaskCategories::IsKillPedTask(pTaskActive, bIsKillPedTask, bIsKillPlayerTask);
    if (bIsKillPlayerTask)
    {
        AddRelationship(pPed, 3);
        return;
    }
    ...
```

nst2 landed 21 more the same way (`CStreaming::LoadZoneVehicle`, `CTaskManager::SetNextSubTask` and
`ParentsControlChildren`, `CTrain::RemoveRandomPassenger`, three Camera.cpp functions with all four count-fragile ones
kept, ...). The other answer is a declaration before the block, with the block kept: `LinkEntryExit`'s pOtherEE,
`CreateAssociations`' three names, `RemoveAllRandomPeds`' pPed, `CountPlanesAndHelis`' pVehicle, `CStaticShadow::Free`'s
two pointers on one line; the rows' depth tells them apart. `CEntity::RegisterReference` was three sibling `if
(CReferences::pEmptyList == NULL)` blocks (tests at 248:5, 265:5, 283:5, their loops at depth 2), not Android's outer
`if` with nested ones. cl 13 gave the flat form the same bytes in 29 of 30; `CPedGroupIntelligence::AddEvent` is 72
bytes off at +12 without our `else` (cl keeps the first test's return copy only with it), and
`CWanted::CanCopJoinPursuit`'s pCopToBeDisplaced in a block 6 bytes off (dmp2): both cl-needs-ours on #3403.

Depth needs the file's indent: libGTASA's TaskManager.cpp is 4-space with `if(` (AddSubTasks' 306:5/28 and 313:41), and
a macro call's row at the macro name's column (TaskGangs.cpp's REGISTER_REFERENCE 4852:2,
[11-20-1524](2026-11-20-1524-a-declaration-row-at-the-initialisers-first-column-holding-a-globals-load-is-a-macro-initialiser.md))
marks a depth too. Where a file mixes tabs and spaces (Camera.cpp, skeleton.cpp's RsGetPresetViewDescription) the
columns can't say, and the DWARF scopes decide or the block stays. The `== NULL` spellings came from the load's column
([11-20-1705](2026-11-20-1705-a-null-tests-spelling-shows-in-where-the-pointers-load-sits-on-the-if-line.md)): with `==
NULL` both the load and the branch are at the condition's first column (LoadZoneVehicle at :6, AddAudioEvent at 39:5).
The opposite reading, a block round the rest of a body, is
[11-14-0233](2026-11-14-0233-a-dwarf-lexical-block-round-the-rest-of-a-body-is-an-if-not-an-early-return.md).

**In a loop, the early exit is a `continue` (erf, #3805).** erf's scan (`fm/erf/scan.py`, see
[11-20-1528](2026-11-20-1528-cl-keeps-the-block-order-of-if-x-return-a-else-and-changes-it-for-the-inverted-form.md))
lists the other direction too: ours deeper, inside an `if (...) {` body (45 functions). Two landed, same bytes.
`CAnimBlendAssocGroup::CreateAssociations(const char *)` (4ce220) has `pClump` (117) beside `pModelInfo` (106) in the
loop body's block, not under the test, and rows 118-129 one tab shallower than ours. Its body went from
`if (pModelInfo) { ... } else m_numAssociations++;` to

```cpp
        if (!pModelInfo)
        {
            m_numAssociations++;
            continue;
        }

        RpClump *pClump = (RpClump *)pModelInfo->CreateInstance();
```

with the count still on both paths, as cl needs (AnimBlendAssocGroup.cpp:80-86). `CPlaceable::AllocateMatrix`
(54f560), `pLink` (552) at function scope, became `if (m_pMat) return;` and the flat body; its test's sense came from
the row's one column
([11-20-1705](2026-11-20-1705-a-null-tests-spelling-shows-in-where-the-pointers-load-sits-on-the-if-line.md)). erf2
(#3811) went through the rest of the 45 and landed none: most had body rows already at our depth (the DWARF was
shallower only because LLVM drops a block that holds no variable), mixed offsets or mobile bodies. erf's lead
`CTaskInteriorSitInChair::ProcessPed` (676d30) went the other way, into `if (pInteriorGroup) { ... }`, with its two
`&&` tests split into nested ifs by rows 1167/1170 and 1207/1209.

erf2 also landed one more declaration before the blocks, where the rows keep both blocks.
`CCollision::CalculateTrianglePlanes(CCollisionData *)` (416330) declared a `pLink` in each arm of `if
(pColData->m_pTrianglePlaneArray) {...} else {...}`; libGTASA has one `pLink` DIE (969) at function scope, ahead of the
971 test, and row 976:21 is the call's column in `\t\tpLink = pColData->GetLinkPtr();`, an assignment at depth 2, not a
declaration. So `CLink<CCollisionData *> *pLink;` went to the top and both arms assign it (Collision.cpp:1764, 1771 and
1782), same bytes. Before landing anything from scan.py's list, read the body rows' columns: in
`ClearSpaceForMissionEntity`, `CRope::Update`, `CObject::CObject(CDummy *)`, `DoSunGlare` and
`CTaskComplexKillCriminal::CreateFirstSubTask` (68dc60) they were already at our depth, and only the variable trees
differed. erf2's two leads where cl may need ours: `CTaskComplexEnterCar::GetCameraAvoidVehicle` (63a690,
TaskCar.cpp:224; two early null returns at 1981/1984, a switch at 1990:2 and a return at depth 2, 2006:10, where #2085
measured early returns and a switch as differing) and `CTaskComplexUseMobilePhone::MakeAbortable` (634930,
TaskBasic.cpp:2697; `rt` at function scope with const 0, 5950:20 `rt = ...`, 5961 a plain `if(`).
