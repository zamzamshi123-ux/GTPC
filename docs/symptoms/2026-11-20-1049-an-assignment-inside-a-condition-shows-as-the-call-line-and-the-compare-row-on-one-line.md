# An assignment inside a condition shows as the call line and the compare row on one line

Family: order

**Symptom:** a local is declared early in libGTASA's DWARF and has no assignment row of its own. The call that gives
it its value (an inlined record's `call_line`) is on the same line as the `if` that tests it, at the same column as
the compare.

**Try:** write the assignment inside the condition. A separate assignment statement puts the compare a line later.
`CAEExplosionAudioEntity::UpdateParameters` (dcl2 #3569) declares `fOldEmittedVolume` at function scope (121), and
the `GetEmittedVolume` call line and the compare row share 126:6. r15c reproduces both with this form, and cl gives
the same bytes:

```cpp
float fOldEmittedVolume;

if (PlayTime > 0)
{
    if ((fOldEmittedVolume = pSound->GetEmittedVolume()) > 0.0f)
    {
        pSound->SetEmittedVolume(MAX(fOldEmittedVolume - 1.0f, 0.0f));
    }
}
```

aud5 (#3575) found the same shape in `CPedIntelligence::IsInACarOrEnteringOne`: each `FindTaskActiveByType` call
shares a test row at column 6, a depth-1 `if (` condition. That fits `if (pTask = FindTaskActiveByType(X)) return
...;` three times and then `return NULL;`. afx (#3582) landed it with the same bytes (the `!= NULL` and bare spellings
both fit the rows).

**It also explains a declaration line with no code (lds16, #3885).** In `CVehicle::SpecialEntityCalcCollisionSteps`
(6d0e90) the DWARF declares `fStepDistSqr` at Vehicle.cpp:1118, and libGTASA has no row on 1118. Row 1119 holds
everything: MagnitudeSqr's inlined call, both time-step multiplies (1119:50 and 1119:72), the `>=` (1119:96) and the
branch (1119:5, the condition's first bracket). The local's location starts at the second product. Declared on its own line and assigned inside the
test, the line fits these columns exactly:
`if((fStepDistSqr = m_vecMoveSpeed.MagnitudeSqr()*CTimer::GetTimeStep()*CTimer::GetTimeStep()) >= ...` with one tab.
So the code is now (Vehicle.cpp:778-779):

```cpp
float fStepDistSqr;
if ((fStepDistSqr = m_vecMoveSpeed.MagnitudeSqr() * CTimer::GetTimeStep() * CTimer::GetTimeStep()) >= 0.4f * 0.4f)
```

cl gives the same bytes. The function's #1162 tag stays: with `GetMatrix()` for the tagged line as well it is still 8
bytes from +fd.

**Measured by its columns, and in a `while` (ait, #3895).** ait swept the tree for this shape and found three rules.

- **The computation's column is the test's column plus `len("(x = ")`.** The test's row is at the assignment's own
  opening bracket, and the call (or the first load) that gives `x` its value is that many columns further on. The
  declaration line has no code. Five sites landed with the same bytes:
  - `CTaskSimpleUseGun::RemoveStanceAnims` (61e8e0) has five such tests, at rows TaskAttack.cpp:3236, 3240, 3244, 3248
    and 3252. In 3236 the branch is at :5, the `RpAnimBlendClumpGetAssociation` call at :14, which is 5 +
    `len("(pAnim = ")`, and the `m_pRwObject` load at :61. That is `\tif((pAnim = ...((RpClump*)pPed->m_pRwObject`,
    with DWARF pAnim at 3233 and no code. The load is at the member's column, so the cast has no space before its `*`
    (`(RpClump *)` would put it at :62), as cst2 found for script11's `(CHeli*)`. Ours is TaskAttack.cpp:2603 on.
  - `CAERadioTrackManager::IsVehicleRadioActive` (4e9800): 3421:5 is the test and 3421:18 the call, 13 columns on
    (`(pSettings = `). The DWARF puts pSettings at 3419. Ours is AERadioTrackManager.cpp:2318.
  - `FxManager_c::LoadFxProject` (5c2420): fxLoad.cpp:86:6 is the `cmp` and :16 `OpenFile`, 10 columns on
    (`(fileId = `). PC's `<= 0` stays (fxLoad.cpp:820).
- **An inlined call on a line of its own before the test backs the separate statement.** `CVector::Normalise` (59c910)
  declares MagSqr at DWARF 63, `MagnitudeSqr`'s inlined call line is 65 and the compare is at Vector.cpp:66:6, so
  `MagSqr = MagnitudeSqr();` then `if (MagSqr <= 0.0f)` is right. `NormaliseAndMag` (59c970) is the same with 82 and
  83:6. ait found the same in InteriorBedroom's FurnishBedroom and cheat.cpp's EverybodyAttacksPlayerCheat. Where the
  test folds into an inlined call and has no row of its own (Radar's blip setters, pickups.cpp, script4's
  RemoveScriptSphere, gamelogic's Update), nothing decides the form. About 40 other candidates had no computation on
  the test's row (pointer casts, list-head loads, loop counters).
- **A `while`'s branch takes the `while` keyword's column.** When a loop's first assignment and the one in its body
  share one row and column, the code is a single `while ((x = f()))`. In `CPostEffects::Render` (7046e0) the gallery
  loop's two `fopen` calls (5b38ae and 5b38da) are both at PostEffects.cpp:3107:18, and the branch is at 3107:5. With
  four tabs, `\t\t\t\twhile ((fp = fopen(` puts `while` at 5 and `fopen` at 18. fp's declaration line (DWARF 3106) has
  no code. clang rotated the loop, which made the two calls, and cl 13 gives the same bytes for this form as for the old
  assignment before the loop and again at the end of its body. Ours is PostEffects.cpp:872.

ait left six reverse leads unsettled: `CAEExplosionAudioEntity::UpdateParameters` above (its getter is inlined, so
row 126 has no column to measure the gap from), `CTaskSimpleGunControl::ProcessPed`, LoadObjectPool, FillBoatList,
CameraConeCastVsWorldCollision's do-while and `CShopping::LoadStats`. Its kit and lists are in
`~/.cache/gtasa-pc/fm/ait/` (`kit/scan3.py` finds the shape and `kit/inl.py` lists a function's inlined call lines and
locals by line).

**The local can be declared anywhere, and the extra bracket is one column (lds18, #3904).** lds18 settled ait's
leads and found two more rules:

- **The row backs the form, wherever the local was declared.** ait's scan looked for a declaration line with no code
  just above the test, so it missed `InteriorManager_c::GetBoundingBox` (598090), which declares `pFurnEntity` at the
  top of the function (DWARF 289). Row InteriorManager.cpp:298 still holds both the test and the call. The
  `cmp r1, #0x0` / `cbnz` (44c66e on) are at :9, and each `GetFurnitureEntity` call (44c668 on) is at :57. The gap is
  48, which is `len("(pFurnEntity = ")` plus the 33 characters of `pInteriorGroup->m_pInteriors[i]->`. So the code is
  now `if ((pFurnEntity = pInteriorGroup->m_pInteriors[i]->GetFurnitureEntity(pEntity)))` (InteriorManager.cpp:69),
  with the declaration left at the top (60). Same bytes.
- **The extra pair of brackets adds exactly one column.** In `if ((x = f()))` the test's row is at the assignment's
  own `(`. In `if (x = f())` it is at `x`. So the gap to the call is one longer with the extra pair.
  `CTaskSimpleGunControl::ProcessPed` (625270) has the test (`cmp r0, #0x0` / `beq.w` at 4de18a) at
  TaskAttack.cpp:3666:6 and the `GetTaskUseGun` call (4de186) at :49. That is 43 columns, where the single-bracket
  form's r15c table gives 42 ([13 55]). The file writes `if(` with no space, so every test is at its depth's column
  minus one. The code is now `if ((pTaskUseGun = pPed->GetPedIntelligence()->GetTaskUseGun()))`
  (TaskAttack.cpp:2917). Same bytes.

The other leads:

- **UpdateParameters is kept.** `GetEmittedVolume`'s inlined call line is 126, the test's row (126:6). A separate
  statement would put the call on a line of its own.
- **`CBoat::FillBoatList` is kept.** Row 1588 has the test (:10), both `vmul`s and the `vadd`, so the assignment is in
  the test. The one-column gaps are only the `X*X + Y*Y` spacing.
- **CameraConeCastVsWorldCollision is kept.** 7432:3 (the `}` of the do-while) and the `vsub` at :28 are on one row,
  which is `} while((delta = highest - lowest) > lim);` spelled `while(`.
- **LoadObjectPool is mobile's body** (line-diff ratio 0.41).
- **`CShopping::LoadStats` is left open.** Its `pSectionName` is declared in the loop header on 205, with both
  `GetNextSection` calls at 205:30 and the test on 206:6, and no spelling found fits both columns.

lds18's result file is `~/.cache/gtasa-pc/fm/lds18-result.txt`.
