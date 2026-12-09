# A row on a local's DWARF line with its value set there is an initialiser at the use, no row there is a bare declaration, and the columns decide

Family: locals

**Symptom:** an untagged local is declared one way in ours and the other way in libGTASA. Ours declares it bare and
assigns it some lines later, while libGTASA's DIE line holds a row and the local's first range starts there. Or ours
has `T x = e;`, while libGTASA's DIE line has no row and the range starts on a later line. cl 13 gives the same bytes
either way, so nothing in the build shows the difference.

**Try:** read the shape from two numbers. D is the DIE's `decl_line`. R is the row of the instruction just before the
local's first range starts, or the inlined call's `call_line` when that instruction is inlined. A row on D with R == D
means an initialiser. No row on D and R > D means a bare declaration and a later assignment. shp (#3960) ran this over
every accepted cl 13 function mapped to libGTASA, about 9,500 functions and 30,000 locals (kit and outputs in
`~/.cache/gtasa-pc/fm/shp/`). A candidate landed only when all four of these held:

1. Android's own r15c compile of the same shape misses libGTASA's pattern.
2. A tab-indented r15c splice of the other shape into Android's file reproduces it: the row on D, and R-D.
3. The splice's statement column on D or R is libGTASA's. `x = ` and `T x = ` start the expression at different
   columns.
4. Whole-file try-func is identical.

Eighteen locals in twelve functions changed, all with the same bytes. Some examples:

- **Initialiser at the use.** `BoneNode_c::Limit` (617650) has DIEs 308, 309, 340 and 341 for `fTempMinY`,
  `fTempMaxY`, `fTempMinZ` and `fTempMaxZ`, and each line has a row at :31. Ours assigned them after bare
  declarations, which would put the row at :25. They are now `float fTempMinY = m_minLimit.y;` and so on, each where
  it's used (BoneNode.cpp:140-149). `CClothesBuilder::CopyGeometry` (5a5340) has `pMT` and `pSkin` twice, as DIEs
  1570/1571 and 1629/1630 in two blocks, with rows 1570:24 and 1571:19. `pSkin = ` would give :11
  (ClothesBuilder.cpp:960-961, 1002-1003). `CColAccel::endCache` (5b2ad0) has rows 158:21 and 158:36 for `writeSize`,
  and 159:22 for `int32 outputSize = CFileMgr::Write(` (ColAccel.cpp:58-59).
- **Bare declaration, then an assignment.** `CVehicleModelInfo::GetWheelPosn` (4c7d20) has `pFrame` on 1569 with no
  row, and the call on 1570:11. Only `pFrame = CClumpModelInfo::GetFrameFromId(` puts the call at :11. The
  initialiser puts it at :20 on D. `GetOriginalCompPosition` (4c7dd0) is the same (VehicleModelInfo.cpp:1245-1246,
  1049-1050). `CVisibilityPlugins::IsAtomicVisible` (732990) has `sphere` on 1527 with no row, and 1528:9/:12, which
  is `sphere = *RpAtomicGetBoundingSphere(pAtomic);` exactly (VisibilityPlugins.cpp:935-936).
  `CCheat::EverybodyAttacksPlayerCheat` (439c70) has `i` on 1817 with no row and the inlined `GetSize` at 1818, so it
  is `int i;` and then `i = pool.GetSize();` (cheat.cpp:924-925). Android's initialiser puts the inline on D.
  `CProjectileInfo::AddProjectile` (737c80) has `TempActiveCam` on 307, `Right` on 308 and no row on either, then
  309:19/:29. So `int TempActiveCam; CVector Right; TempActiveCam = TheCamera.ActiveCam;` (ProjectileInfo.cpp:194-196).

Two limits came out of it:

- **A copy initialiser emits nothing on its own line.** `T x = y;`, and a cast of `y`, give no instruction on D, so a
  missing row on D says nothing about the form. `CClothesBuilder::PreprocessClothesDesc`'s `compToChange` (DIE 490)
  has no row on 490, and the next row is 491:7, an `if(`. Ours, `int32 compToChange = k;` (ClothesBuilder.cpp:490),
  already fits. So the "no row on D" reading needs check 1: aud36 (#3969) confirmed that for cheat's `i`,
  IsAtomicVisible's `sphere` and AddProjectile's `TempActiveCam`, Android's initialisers do put a row on D under r15c,
  so the missing row there is evidence.
- **R-D from a splice is necessary but not sufficient.** The columns decide. Three `AffectsPed` functions in Events.cpp
  fit R-D for `pTask`/`pTask2`, but libGTASA's D+1 holds two calls: 1340:9 and :117 in
  `CEventPedCollisionWithPed::AffectsPed`, and :8 and :114 on the same line in the sexy-ped and walk-into-ped ones
  (4295, 4028). That's one statement holding both lookups, a control-flow form and not a local's shape. 31 more splits
  reproduce "no row on D, later range" but not libGTASA's R-D. Placing those means reading each row between D and R, and
  they are left as leads in `~/.cache/gtasa-pc/fm/shp/out/splice.jsonl`.

This is the tree-wide form of vlt's first rule, which found a separate assignment from an expression-only row
([11-23-1635](2026-11-23-1635-libgtasas-ranges-rows-and-die-orders-give-a-locals-statement-shape-a-separate-assignment-the-order-first-set-a-copy-in-an-else-arm-or-an-if-not-a-ternary.md)).
Declaration order and place are in
[11-23-1015](2026-11-23-1015-declare-locals-in-the-order-and-place-libgtasas-decl-lines-and-scopes-show-not-in-the-die-order-of-a-one-line-declaration.md).

**Round 3 (shp3, #3974).** shp3 took the leads shp2 (#3968) left and spliced each candidate with the exact text it then
landed. Five locals in five functions changed, all with the same cl 13 bytes:

- `CAnimManager::AddAnimationAndSync` (4d3b30): `pAnimBlendClump` (DIE 404, no row on 404) has its load on 410:20.
  `pAnimBlendClump = RPANIMBLENDCLUMPDATAPTR(pClump);` one tab in puts the macro at :20, and the initialiser at :41.
  The range is [+0x30,+0x70) in r6 either way, so the column decided, and the split went in before the sync test
  (AnimManager.cpp:250-252).
- `List_c::RemoveHead` (4a8e70): `returnPtr` (312, no row there) is r0 over the whole function, [+0x4,+0x2c).
  `m_head`'s load and test are on 314:6, `m_head == m_tail` on 318:7 and :17, and `m_head->m_next` on 326:21. Both
  `bx lr` are on the closing brace, 343:1. `ListItem_c *returnPtr = NULL;`, then `if (m_head) { returnPtr = m_head;
  ...; return returnPtr; } return NULL;` with `m_head` read directly gives all of it (fxList.cpp:62-85). Ours
  initialised from `m_head`, which added a :26 row on 312 and gave [+0x4,+0xa). A bare declaration also gives
  [+0x4,+0xa), so the NULL initialiser is what gives the whole-function range. One final `return returnPtr;` puts
  the returns on its own row at :2, as
  [11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md)
  has it.
- `CEntryExitManager::GotoNextEntryExit` (43fef0) and `GotoPreviousEntryExit` (43ff60): `pNext` (787, 811) has only
  [+0x4c,+0x6a) and [+0x54,+0x72) in r4, from the GetSlot loop. libGTASA loads and tests `gpEntryExitCycle` itself
  (789:5 and 813:5), and the inlined GetJustIndex is called on the next rows (792:11, 816:11). So `pNext` is a bare
  declaration, and the test and the index read `gpEntryExitCycle` (entryexits.cpp:486-492, 509-515). Ours copied it into
  `pNext` first, which added [+0x6,+0x14) and [+0x22,+0x26) and a declaration row.
- `CStuntJumpManager::Update` (49c490): `pString` (393, no row there) has `Get` on 395:23, the same column as the
  "REWARD" assignment on 412:23, and the function's tests are depth-4 `if(`s (370:8, 397:8, 402:8, 414:8). That is
  `pString = TheText.Get("USJ");` at depth 4, two lines below a bare declaration (stuntjump.cpp:207-209).

Two rules came with them:

- **A copy or a cast emits no code, so the local's range starts where its source was defined.** shp2 had listed 46
  "range starts before D" leads where the local is a copy or a pointer cast of something else. None landed. The
  range shows where the source was set (a parameter, a constant, a switch case's value, `this`), not whether the
  local was initialised or assigned, and a copy leaves no row to place the assignment by. This widens the first limit
  above: R < D on a copy isn't initialiser evidence either. The list, with a reason for each, is in
  `~/.cache/gtasa-pc/fm/shp3-result.txt`.
- **A member call's column is the member's name.** clang puts the call to `TheText.Get(` at `Get`, so an initialiser
  and a split differ by the width of the declarator in front, as with any expression
  ([11-19-2311](2026-11-19-2311-a-pointer-member-call-at-the-statements-column-is-a-macro-at-the-methods-column-a-plain-call.md)
  has the same for a pointer member call).

shp3 also checked `CEventHandlerHistory::IsRespondingToEvent` (4b8b90). Its `b` is 0 over [+0x14,+0x22) and 1 over
[+0x22,+0x54), and ours (a bare `bool b;`, `b = (m_pCurrentEventActive || m_pStoredEventActive);` in the -1 arm, `b =
false;` at the top of the else arm) gives that list, the 84 bytes and the rows (EventHandler.cpp:66-83). So a 0-then-1
list isn't always a literal `= true` store, and
[11-23-1432](2026-11-23-1432-a-const-value-0-on-a-flag-assigned-a-calls-result-is-clang-dropping-the-range-and-a-0-then-1-list-can-be-a-literal-true-store-or-b-equals-x-or-y-so-splice-before-converting.md)
now says how to tell.

**Round 4 (flt, #3982): bare declarations in the fleet's folders.** flt re-ran shp's fleet candidates (shp's
`differ.json`, 30 of them) through shp's splice with tab indents. Five gave libGTASA's R-D exactly, and two landed, each
now a bare declaration and an assignment on the next line, with the same bytes (rows and lists re-read):

- `CAutomobile::ProcessControl` (6b1880): `fWheelRatioDiff`'s DIE is 5725, with no row there, and its range starts
  after the `vsub.f32 s21` on 5726:40. Row 5726 has :21, :40 and :42, which two tabs in is `fWheelRatioDiff =
  m_aRatioHistory[i] - m_aWheelRatios[i];`. An initialiser would put the row on D, at :27, :46 and :48
  (Automobile.cpp:8220-8221).
- `CPed::PlayFootSteps` (5e57f0): `taskPtr`'s DIE is 5126, with no row there. The inlined `GetPedIntelligence` and
  `GetTaskActiveSimplest` are called from 5127, and the `if` is on 5128 (:16 the `GetTaskType` call, :7 the compare).
  An initialiser would put the inlined calls on D and the `if` on D+1 (Ped.cpp:2419-2421).

The other three (`RequirePistolWhip`'s `pTaskUseGun`, `PreRender`'s `fAutomobileSpeed`, `ConvertToRealObject`'s
`pObject`) have columns no spelling of the split fits, or need a control-flow change, and are leads in
`~/.cache/gtasa-pc/fm/flt-result.txt`.
