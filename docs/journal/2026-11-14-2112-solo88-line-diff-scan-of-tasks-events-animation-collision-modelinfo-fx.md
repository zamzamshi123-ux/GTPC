# 2026-11-14: solo88, line-diff over Task, Event, Animation, Collision, ModelInfo and FX files

**Done**
- Ran `tools/line-diff-fixup.py` over every `matching` function of 40 bytes or more in the Task (but TaskJumpFall,
  TaskCollisionResponse and TaskPlayer, which are held), Event, EventHandler, Animation, Collision, ModelInfo and Effects
  files: 2,857 functions, 2,255 compiled. Dropping, as solo82 and solo84 did, mobile rewrites (similarity under 0.85),
  same-count `col` hunks, merges on folded lines and tagged sites, and also hunks Android's own text has on the same
  original line, left 76 functions; all were read. Events.cpp's five were left (#36's functions are zyqvolt's).
- Switched to the original's form (each matches alone, and the full build does):
  - `CTaskSimpleFight::SetPlayerMoveAnim` (61c9b0): `fBlendLength`, the sum, and `x / fBlendLength` for each blend
    (TaskAttack.cpp:900, `+` at 86; 901, `/` at 68), for a reciprocal `fBlendScale` multiplied in; and
    `m_nLastCommand = m_nNextCommand = MCOMMAND_IDLE` (896: the second `=` at 35), for the chain the other way round.
  - `CTaskSimpleUseGun::SetMoveAnim` (61e3f0): `fBlendAmountForMovement * m_vecMoveCommand.x / fMoveLength`, Android's,
    for `fBlendScale = 1.0f / fMoveLength`; the stance blend's `+ -8.0f * CTimer::GetTimeStep() / 50.0f` and
    `GetBlendDelta() * CTimer::GetTimeStep() / 50.0f`, for `GetTimeStep() * (8.0f / 50.0f)` and `* (1.0f / 50.0f)`.
  - `CTaskSimpleFight::GetAvailableComboSet` (61c7f0): the DWARF's `blockIndex` (788) assigned before the `m_loaded`
    test (801:36, then 803), as Android has it.
  - `CTaskSimpleThrowProjectile::ProcessPed` (62af50): `m_nButtonCounter * 50.0f / 1000.0f` (4037, same count as
    Android's), for `* (50.0f / 1000.0f)`.
  - `CScriptedBrainTaskStore::Clear` (6357f0): `delete ms_entries[i].m_pTask;` with no `if` (6564 has one row, at the
    statement's column), for `if (ms_entries[i].m_pTask) delete ...`: delete's own null test is the one the asm has.
  - `CTaskComplexGoToPointAiming::ControlSubTask` (6689e0): `vecGunStrafe.y = -1.0f*DotProduct(...)` on one line
    (1113: `=` at 21, `*` at 28), for a second statement `*= -1.0f`. The comment that said cl spreads `-1.0f *` over
    the sum no longer holds.
  - `CTaskComplexAvoidEntity::ComputeSphere` (66f6c0): Android's `r2 = GetBoundRadius() * GetBoundRadius()` (4262, `*`
    at 60), for a local `r` squared on the next line.
  - `CTaskComplexTrackEntity::CalcTargetPos` (65f780): `pedToTarget.MagnitudeSqr()` (2229, one row at the `=`), for
    the bracketed sum of two squares.
  - `CTaskInteriorLieInBed::CTaskInteriorLieInBed` (675e20): an if/else for `m_animOffset`, after the flags (1299:6,
    the last line), for a ternary among them.
  - `CTaskComplexBeInCouple::GetPartnerSide` (683840): `if (fDist >= fEps) return SIDE_RIGHT; else return SIDE_LEFT;`
    (2441 and 2443), for a ternary return.
  - `CColStore::EnsureCollisionIsInMemory` (410ad0): the DWARF's `pPlayer` (479:21) tested at 480, for
    `if (FindPlayerPed(-1))`.
  - `CAnimManager::Shutdown` (4d4130): `CStreaming::RemoveAnimations(i)`, the inline the DWARF lists at 62, for
    `RemoveModel(i + 25575)`.
  - AnimBlendUpdate.cpp and AnimManager.cpp: `IsFlagSet(ASSOC_PARTIAL)` and `IsFlagSet(ASSOC_MOVEMENT)`, the inline
    the DWARF lists at each site of the frame callbacks, `AddAnimation` (both) and `BlendAnimation`, for the
    `IsPartial()`/`IsMovement()` getters, which are no longer called from these files (the header keeps them).
- Tagged #2515: `CTaskSimpleIKChain::ProcessPed` (633c80), the `m_endTime` if/else, where the original's rows (5207) are
  those of Android's `m_endTime = m_time; if (m_time != -1) m_endTime += currTime;`, 243 bytes off here, as is a ternary.

**Learned**
- cl 13 turns two divisions by one float into a reciprocal and two multiplies, and folds `n * 50.0f / 1000.0f` and
  `GetTimeStep() / 50.0f` chains the way the bracketed constants gave: a reciprocal or bracket in matched code is
  worth trying without.

**Left**
- `CTaskComplexUseSequence::CreateFirstSubTask` (6354d0): Android's `&` and its ternary are both off; PC's branches
  fit `&&`.
- `CTaskSimpleFight::ChooseAttackPlayer` (624710): Android's `m_nComboSet >= MCOMBO_UNARMED_1 ? ... : 0` isn't in
  PC's code. `CTaskComplexGangLeader::ControlSubTask`: PC has the unparenthesised `& 0xf == 0`, where 211's rows test the
  frame counter, so mobile fixed it.
- `CTaskComplexFollowPointRoute::CalcBlendRatio`/`CTaskComplexFollowNodeRoute::CalcBlendRatio`: line 1803's columns
  (21, 26, 34) fit neither text; the placeholder macro stays.
- The rest are mobile changes (LOD atomics, `m_deleteUncompressed`, compressed normals, SetPedState being a call on
  PC), PC-only code (CReplay, printf), row scheduling on identical text, or constant arguments the prelude made loads.

**For Android issues** (the maintainer's)
- `CTaskComplexFollowPointRoute::CalcGoToTaskType` and `CTaskComplexFollowNodeRoute::CalcGoToTaskType`: the index
  clamp is an `if` (1610: columns 6 and 15, then 1611) and the sprint test an `if` (1636:7), not ternaries.
- `CColAccel::cacheIPLSection`: an if/else-if on `m_iCacheState` (334, one row at column 5), not a switch.
- `CTaskComplexBeInCouple::GetPartnerSide`: PC's bytes need `fPlaneDist = -DotProduct(...)` and `fDist = ... +
  fPlaneDist`, and the RIGHT return first.
