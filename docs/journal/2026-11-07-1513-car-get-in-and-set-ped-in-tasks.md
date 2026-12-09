# #255 part 2: get-in, shuffle, door-wait and set-ped-in tasks

Building on #979 (part 1), this matches the next seven classes of `TaskCarAccessories.cpp`, all 61 functions:
`CTaskSimpleCarGetIn`, `CTaskSimpleCarShuffle`, `CTaskSimpleCarWaitToSlowDown` (`CTask_86ED98`),
`CTaskSimpleCarWaitForDoorNotToBeInUse` (`CTask_86EDBC`), `CTaskSimpleCarGoToPointNearDoorUntilDoorNotInUse`
(`CTask_86EDE0`), `CTaskSimpleCarSetPedInAsPassenger` (`CTaskSimpleCarSetPedInVehicle`) and
`CTaskSimpleCarSetPedInAsDriver`.

Android's code matched almost as it is. What differed: `CTaskSimpleCarGetIn::StartAnim`'s switch (a case per door and no
default, in another order), `IsValidTargetDoor`'s order of doors, a comparison's operands in
`CTaskSimpleCarWaitToSlowDown::ProcessPed`, two returns of a `bool` call (`? false : true`, and `if (...) return true;
return false;`), `== true` dropped, `GetPositionInAnim`'s second test turned round, and an inline `GetTargetDoor` for
`CTaskSimpleCarGoToPointNearDoorUntilDoorNotInUse::Clone`'s registers. The three new findings are in `docs/symptoms/`.

Name-like labels that failed the name check were renamed to their Itanium names across `asm/`: the `__clone` and
`__getId` of `CTaskSimpleCarGetIn` and `CTaskSimpleCarShuffle`, `CTaskSimpleCarSetPedInVehicle__clone`, `__getId` and
`__m18` (the class is `CTaskSimpleCarSetPedInAsPassenger`), and `_ZN20CTaskSimpleCarGetOut13MakeAbortable...` at
`647160`, which is `CTaskSimpleCarSetPedInAsDriver::MakeAbortable` (its vtable's slot 6).

Next: the rest of #255, from `CTaskSimpleCarGetOut` (`6471d0`) on, and `CTaskComplexGoToCarDoorAndStandStill`.
