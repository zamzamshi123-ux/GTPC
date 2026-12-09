# A store's row is at its `=`, so stores at the first and second `=` of one line are a chained assignment, and a test at a `((` with its store on that line is an assignment inside the test

Family: order

**Symptom:** a byte-identical function's statements are split or joined differently from libGTASA's line map. Ours
has two statements where libGTASA has one line, or one where it has two. Most of these are one statement wrapped over
lines, or a control head and its body on one line, which is layout. A few are another statement form, and the bytes
can't tell which.

**Try:** read where each kind of row sits. clang puts a store's row at its `=`, a compare and branch at the
condition's first character, and an increment or decrement at its operator. sjc (#4050) sorted rsw12's 3673
split/joined residuals that way: 2660 are one wrapped statement and 311 a head and body on one line (layout). It landed
39 statements in 16 functions, each checked by an exact r15c splice of the landed text, with the same bytes.
Each row below was re-read:

- **A chained assignment.** All the stores sit on one row line, at the `=` columns of `A = B = v`, and the store
  further right is the inner one, made first. `CTimer::Stop` (561aa0) stores at Timer.cpp:461:138, :102, :67 and :33,
  in that order, which is a four-target chain, now `m_snPreviousTimeInMilliseconds = m_snPPreviousTimeInMilliseconds =
  ... = m_snTimeInMilliseconds;` (Timer.cpp:202-203, wrapped at 120). `CPathFind::RemoveInterior` (44e1a0) stores at
  6841:67 then :38 (`NewAdjNodeIndex[Region][k] = OldAdjNodeIndex[Region][k] = -1;`, pathfind.cpp:2885), and
  `CPlayerPed::FindPedToAttack` (60c5f0) at 4802:22 then :11 (`Point1.z = Point2.z = 0.0f;`, PlayerPed.cpp:1530).
- **An increment's place.** The operator's column shows prefix or postfix, and the test's row shows the line it's on.
  `CTimer::Suspend` (5619d0) increments at 401:15, the `++` after `\tgSuspendDepth`, and compares at 402:5, so it's
  `gSuspendDepth++;` and then `if (gSuspendDepth <= 1)` (Timer.cpp:161-162). `CPedList::FillUpHoles` (699e20) has the
  `++` at 193:23 and the store at :27 (`m_aMembers[WritePos++] = m_aMembers[ReadPos];`, formation.cpp:156).
  `CRunningScript::Process` (469f00) stores at 4473:14, loads at :16 and decrements at :24, all on one line
  (`PCPointer = PCStack[--StackDepth];`, script.cpp:3914).
- **An assignment inside the test.** The test's row is at the inner `(` of `((` and the right-hand side's row is on
  the same line. `CAERadioTrackManager::CheckForMissionStatsChanges` has `cmp r1, #0x1` at 1568:6, the store at :29 and
  the `GetStatValue` call at :31. That's `\t\tif((m_nStatsPassedCasino3 = CStats::GetStatValue(...)) == 1)`, now
  written `if ((m_nStatsPassedCasino3 = CStats::GetStatValue(PASSED_CASINO3)) == 1)` (AERadioTrackManager.cpp:1035)
  and at 21 more stats. The one libGTASA puts on two lines, with the store at 1555:24 and the test on 1556, stays two
  statements. `CAECollisionAudioEntity::GetCollisionSoundStatus` loads the status at 1079:59 and compares at :7
  (AECollisionAudioEntity.cpp:483).
- **Statements on one line are layout.** Where the columns step by exactly one statement's width, the original just
  wrote several statements on a line. `CMatrix::SetUnity` has rows at :5 and :27 on each of lines 216 to 219 of
  libGTASA's Matrix.cpp. They're 22 columns apart, which is two `rx = 0.0f; ` widths. sjc left these, and
  CClock::Update's if/else, as they are.

All of these are plain forms. Under the maintainer's 2026-11-24 "Readable is enough" ruling
([CONTRIBUTING.md](../../CONTRIBUTING.md)) they're ways to read what the original wrote, not reasons to tag. cl 13
keeps a chain's store order as written
([11-20-1526](2026-11-20-1526-cl-keeps-the-source-order-of-same-value-tests-chained-assignments-constant-stores-and-an-x87-copys-store.md)),
and a chain can also explain a large constant offset on a line
([11-24-0551](2026-11-24-0551-a-row-after-the-swapped-expression-bounds-the-right-operands-room-a-relational-flip-can-change-clangs-bytes-and-a-large-constant-offset-is-a-second-statement-or-a-chained-assignment.md)).

**What the rows can't tell.** A pointer assigned inside a test (`CPed::RemoveWeaponAnims`,
`CWorld::TestSphereAgainstWorld`, `CTaskSimpleCarDrive::SetPedPosition`, two `AffectsPed`s) puts the assignment in
the test, but the columns fit both `if ((p = f()))` and `if ((p = f()) != NULL)`. Separate declarations and one comma
declaration wrapped over lines (`CQuaternion::Get`, `CVehicle::DoHeadLightReflectionTwin`) fit the rows and DIE lines
alike. `CEventGroup::Reorganise` is space-indented in libGTASA, so its columns weren't trusted. sjc's filter and
splices are in `~/.cache/gtasa-pc/fm/sjc/` (README.txt, `filter.py`, `form.tsv`).
