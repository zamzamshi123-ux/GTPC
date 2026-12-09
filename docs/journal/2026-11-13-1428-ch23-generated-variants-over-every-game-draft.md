# 2026-11-13: eleven generators of one-change source variants over every game draft; ProcessLineOfSight 382 to 140 (ch23)

Follows ch20's two merged-copies sweeps (2026-11-13-1304, -1332). Nothing matches in this one.

**Done**

- A framework and eleven generators for the mechanical findings of the last two days, run over every draft of the
  game outside Camera.cpp and config/rewritten.csv: 98 drafts in 62 files, found by their `#ifdef NONMATCHING`
  blocks and by the body of each `nonmatching` row's function (so drafts outside such blocks are in). Each variant
  is one change, compiled once from a scratch copy of the file with `/DNONMATCHING` (the worktree isn't touched),
  and every draft of the file is compared as `try-func.py` does and by cam4's sequence diff (differing instructions
  with targets and addresses normalised). Drafts in claimed files were measured, not changed.

| generator | what it writes | variants | compiled | moved a draft | lower count | matches |
|---|---|---|---|---|---|---|
| cmpflip | a comparison's operands exchanged (`a < b` / `b > a`, `==`, `!=`), in `if`, `while` and `for` conditions | 1967 | 1797 | 592 | 17 | 0 |
| armswap | `if (c) A else B` as `if (!c) B else A`, the comparison negated or under a `!` | 507 | 503 | 316 | 5 | 0 |
| minmax | `MIN`/`MAX`/`Min`/`Max` arguments exchanged; `x = MIN(x, c)` against `if (x > c) x = c`, the constant first or last | 224 | 222 | 162 | 3 | 0 |
| fltdbl | a float literal beside a comparison as a double, and the reverse | 419 | 419 | 309 | 17 | 0 |
| named | a literal against a file-scope constant of the file with the same value, both ways | 428 | 304 | 98 | 0 | 0 |
| degrad | `x * PI / 180.0f`, `x * (PI / 180.0f)` against `DEGTORAD(x)`, the same for `RADTODEG` | 40 | 36 | 2 | 0 | 0 |
| forwhile | `for (i; c; n)` against `i; while (c) { ... n; }` and the increment in the body, in drafts whose comment mentions inlining | 191 | 190 | 30 | 4 | 0 |
| vecwhole | `a = b` against three member stores, `CVector(a, b, c)` against three stores, the stores in the other order | 989 | 374 | 267 | 13 | 0 |
| getter | `p->GetX()` against `p->m_x` and the reverse, four single sites per function | 312 | 146 | 20 | 2 | 0 |
| retend | `return;` added at (or taken from) a `void` function's end, and at the end of its last `if` block | 72 | 72 | 0 | 0 | 0 |
| retlocal | `x = e; return x;` against `return e;`, and `return e;` as `x = e; return x;` for the local returned last | 23 | 22 | 5 | 0 | 0 |
| total | | 5172 | 4085 | 1801 | 61 | 0 |

- `CWorld::ProcessLineOfSight` (56ba00, #174): three `if`s turned round (`nEndX > nStartX`, `LastYTile >
  CurrentYTile` twice), 382 differing instructions to 140, 50 with slots and padding masked; the byte count rises,
  2841 to 4240. Kept in the draft with what's left in its comment. A fourth (`NextYTile >= LoopYTile` in a `for`)
  gives 134 and isn't kept: it's a stand-in for the entry test the original has there.
- A hill-climb on top (each round: every single variant on the current text, then the improving ones added best
  first) and a 32-spelling product of one block: nothing past 140/50 for 56ba00.
- Job 2: `CTaskSimpleFight::ProcessPed` (629920) with every generator on both forms (currentCombo declared after the
  chainsaw test, 12; before it, 118): nothing under 12, the second form's best 100. `CTrain::ProcessControl` (6f86a0)
  with every generator and all 28 getters that compile: nothing under 19 that is a form. Notes in both comments.
  `CVehicle::DoVehicleLights` (6e1a60) measured only, as Vehicle.cpp's drafts are zsrv's: 16 comparisons, 4 arm
  swaps, 3 literals, 5 named constants and 10 getters, nothing under 86 and no getter moves it.

The drafts a variant brought closer (differing instructions; one change unless said), and whether it's a form:

| draft | base | best | by | a form? |
|---|---|---|---|---|
| `CWorld::ProcessLineOfSight` (56ba00) | 382 | 140 | three `if`s turned round | yes: the entry tests agree. Kept |
| `CWaterLevel::SplitWaterTriangleAlongYLine` (6ee5a0) | 247 | 178 | `if (Y3 > Y1)` as `Y1 < Y3` | not read (zyqvolt's file): reported on #287 |
| `someShittyCrash_afterCarBlownUp` (710310) | 426 | 318 | `CVector vec2 = pPointsOut[vertex2]` member by member | not read (zyqvolt's file) |
| `CWaterLevel::RenderBoatWakes` (6ed9a0) | 67 | 52 | two member stores as `CVector2D(...)` | not read (zyqvolt's file) |
| `CPlayerPed::FindWeaponLockOnTarget` (60dc50) | 60 | 36 | `vecForward = m_pMat->GetForward()` member by member | no: the original copies whole through one pointer |
| `sub_5d8590` | 68 | 48 | `vecMove = CVector(...)`, `vecForward = atomicLtm->up`, a `MAX` | no: the constructor's temporary isn't in the original |
| `CProjectileInfo::Update` (738b20) | 204 | 180 | the particle `for` as a `while` | not kept: not read against the inliner's log |
| `CCarCtrl::PickNextNodeRandomly` (42de80) | 461 | 449 | a `MAX` as an assignment and an `if` | not read |
| `CTrain::ProcessControl` (6f86a0) | 19 | 17 | `PositionOnTrack < 0.0` | no: the original compares with the float zero |
| `CBike::ProcessControl` (6b9250) | 13 | 8 | any of a dozen literals as doubles | not read (zsrv's file); the same gain from each suggests a shift |
| `CVehicleModelInfo::PreprocessHierarchy` (4c8e60), `CustomPipeRenderCB` (5d9900), three audio drafts | | 1 to 5 fewer | arm swaps, store order | not read |

Drafts a single getter or member swap moves (2026-11-13-0807: they follow the symbol count), none nearer but the
last: `CAEPedAudioEntity::Service` (4e2ee0), `CAEVehicleAudioEntity::ProcessPlayerJet` (501650),
`CPlayerPed::FindWeaponLockOnTarget` (60dc50), `CTaskSimpleFight::FightStrike` (6240b0) and `ProcessPed` (629920),
`CTaskSimpleCarDrive::ProcessArmBopping` (642ae0), `CTaskComplexGotoDoorAndOpen::CreateFirstSubTask` (66bd40),
`CTaskComplexWalkAlongsidePed::ControlSubTask` (685170), `CTaskComplexFacial::ControlSubTask` (690fc0),
`CBike::ProcessControl` (6b9250), `CProjectileInfo::Update` (738b20), `MainWndProc` (747eb0), `CTrain::ProcessControl`
(6f86a0, 5 of 28), `someShittyCrash_afterCarBlownUp` (710310), and Automobile.cpp's 6ae0d0 draft (`m_fMass` as
`GetMass()`, 17 to 13). Most of these are `m_pRwObject` against `GetRwObject()`. Some of the moves may be the
swap reading another class's member of the same name rather than the count: they weren't read one by one.

**Learned** (docs/symptoms/2026-11-13-1428-*, two files)

- Turning every comparison round, one at a time, finds the `if`s over loops whose spelling the kept entry tests show,
  and only a sequence diff sees it: by bytes the three right changes to 56ba00 look 50% worse.
- A lower count from one generated change is a form only where the original's instructions at that statement are
  that form's. Of the 61 that lowered a count, the comparisons over loops were; the vector, literal and macro ones
  read so far were shifts. Nearly every draft moves with nearly every kind of change (1801 of 4085), so "it moves"
  says little.
- More than half of the getter and member swaps don't compile (166 of 312: private and protected members, or no
  such getter on that class), so that test only reaches public members.

**Decided**

- Only 56ba00's three `if`s are kept: they're the form the asm shows and the spelling GetIsLineOfSightClear's first
  column has (2026-11-13-0437), so no tag. For Android (the maintainer's issue to open): its text has `nStartX <
  nEndX` and `CurrentYTile < LastYTile` there (Code/Core/World.cpp 619, 709, 796), where its compiler gives the same
  code either way.
- No getter or member swap is kept anywhere.
- The generators aren't proposed for tools/ yet: one function moved in 5172 variants, and what made that one
  readable was the sequence diff, which is the part worth having as a tool (it's still cam4's scratch script).
  They're in the session's scratchpad (`ch23/core.py`, `gens.py`, `climb.py`, `combine.py`, `sdiff.py`).

**Next**

- 56ba00: the three slots (fRatio against two tile coordinates), the first column's second entry test, and the
  row's descending loop with x reloaded from its slot.
- Two-change variants for the comparisons (pairs within one block), which the single sweep and the climb miss.
- The getter test with raw reads for the private members, as 2026-11-13-0807 did by hand.
