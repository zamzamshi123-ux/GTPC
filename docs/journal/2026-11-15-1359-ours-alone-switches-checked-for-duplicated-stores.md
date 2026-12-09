# 2026-11-15: #2642's switched lines checked for duplicated stores

**Done:** went through every hunk #2642 changed (165 lines, 63 units) for a statement it made appear twice, or a store
overwritten or never read. The two-store `merge` hunks were done by hand in #2642, and none of them duplicated a store:
RenderReflections and ProcessVerticalLineUsingCache only swap the two stores, and libGTASA's rows put them in Android's
order (Coronas.cpp 1472 then 1473, PointLights.cpp 748 then 749). `Minutes = Minutes % 100` and train's
`WheelHeight += ...` are new stores that are read on the next line. The one store nothing reads, `pModelInfo` in
`CWeapon::Initialise`'s second block, is the original's: the DWARF lists it there with no location, followed by a second
inlined GetModelInfo at line 223. `fMaxAudioZoneVolume + ...` reads the declaration's `-6.0f`, `AddTime` is
`Set(GetTimeInMilliseconds(), t)`, and every `else if` dropped or added follows an arm that returns.

Spot-checked 14 switched functions with `tools/line-diff.py` (412aa0, 424ce0, 5db3d0, 544d50, 5435c0, 5f01a0, 5003a0,
4eac30, 732a40, 5e4c50, 692e80, 6f6030, 44ca40, 717d30). Only one switched line was still flagged.

**Fixed:** `CEscalator::Update` (717d30). #2642 changed the step's `m_pMat->tx` to Android's `GetMatrix().tx` but kept
`m_pMat->ty` and `m_pMat->tz` on the next two lines. The original has all three statements on one line, and its columns
repeat every 37 characters (41 in the two `StepC` loops), which is the length of `pSteps[C]->GetMatrix().tx = Coors.x; `,
so all three use `GetMatrix()` as Android writes them. With that change, all three of the loops' `col` hunks are gone,
and the bytes are unchanged.

**Learned:** line-diff joins lines that the original wrote on one line before it compares them (`layout:`), so a switch
made on the first line alone stays flagged. The stride of the joined columns shows the form of the other lines.

**Next:** `CTaskComplexLeaveCarAsPassengerWait::CreateSubTask` (640be0) has `GetMatrix().GetForward()` and then
`m_pMat->GetRight()`, where Android uses GetMatrix() for both. The row for line 1825 has a single column that fits either
form, so it was left alone.
