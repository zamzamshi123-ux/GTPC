# #255 part 3: get-out, jump-out, force-out, set-out and drag-out tasks

Building on #979 and #991 (parts 1 and 2), this matches the next seven classes of `TaskCarAccessories.cpp`, all 66
functions: `CTaskSimpleCarGetOut`, `CTaskSimpleCarJumpOut`, `CTaskSimpleCarForcePedOut` (`CTask_86EE94`),
`CTaskSimpleCarSetPedOut`, `CTaskSimpleCarSlowDragPedOut`, `CTaskSimpleCarSlowBeDraggedOut` (`CTask_86EF0C`) and
`CTaskSimpleCarSetPedSlowDraggedOut`.

58 matched with Android's code as it is. The other eight needed small changes, all of control flow or expression form:
`CTaskSimpleCarGetOut::ComputeAnimID`'s second upside-down test is after the first one's block, not inside it;
`CTaskSimpleCarJumpOut::SetPedPosition` and `CTaskSimpleCarSlowBeDraggedOut::ProcessPed` have the in-vehicle branch
first and their other return last; `CTaskSimpleCarForcePedOut::ProcessPed` ends `if (!pWaitForPed) { ...; return true; }
return false;`; `CTaskSimpleCarJumpOut::ProcessPed` sets the detach time to 0.07 first, returns through an `if`, and
passes the heading assignment to `SetHeading`; `PositionPedOutOfCollision` subtracts `CVector(0, 0, 0.2f)` from the
position and multiplies `0.3f * GetForward()`; `CTaskSimpleCarSetPedOut::ProcessPed` drops Android's `== true`; and
`CTaskSimpleCarSlowDragPedOut::ProcessPed` has five separate early returns. Three findings are in `docs/symptoms/`.
`CTaskSimpleCarJumpOut::ProcessPed`'s 0.15 is a constant of the file's own (`unk_86ec48`, after `ms_fMinHeightForJump`),
which only `try-func.py --all` caught: every other 0.15f in the game shares `858fcc`.

PC compares `pHandling->AnimGroup + ANIM_VEH_STD` with `AssocGroupId`s (as `TaskCarUtils.cpp` already does), and the
two set-out tasks store `m_nPedState` directly, made possible with `friend` declarations in `CPed` as #31's part-2
branch does for `CTaskComplexLeaveCarAndDie`.

Labels renamed to their Itanium names across `asm/`: the `__clone` and `__getId` of `CTaskSimpleCarGetOut`,
`CTaskSimpleCarJumpOut` and `CTaskSimpleCarSlowDragPedOut`, and the out-of-line inlines `CPlaceable__GetRotation`
(`_ZNK10CPlaceable10GetHeadingEv`) and `CEntity__SetHeading` (`_ZN10CPlaceable10SetHeadingEf`), whose old names failed
the name check; script2's draft aliases were updated with them.

Next: the rest of #255, `CTaskComplexGoToCarDoorAndStandStill` and everything from `CTaskComplexCarSlowBeDraggedOut`
(`648490`) on.
