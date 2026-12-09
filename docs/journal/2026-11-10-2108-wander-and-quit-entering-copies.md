# 2026-11-10: the wander tasks' and CEventLeaderQuitEnteringCarAsDriver's copies

**Done:** `CTaskComplexWanderStandard` and `CTaskComplexWanderCriminal` (constructors, `Clone`, `GetWanderType`, destructors and
`??_G`, 48e4f0 to 48e720) from script8.cpp, `CEventLeaderQuitEnteringCarAsDriver`'s eight inline functions (63a110 to 63a1e0)
from TaskCar.cpp, its `AffectsPedGroup` (4b1010, Android's body) and `TakesPriorityOver` (4b1040) from Events.cpp, and
`CTaskAllocatorKillThreatsBasicRandomGroup`'s constructor (5f68c0) from PedGroup.cpp.

**Learned:** the `CTask_85A200`-style labels are named by the vtable rows in `config/aliases/` (`??_7CTaskComplexWanderCriminal@@6B@`
is `__vt__CTask_85A23C`), and accepting a function that refers to a vtable writes alias rows for every entry, which names the
`dummy_` functions in it: that's how 63a130, 63a140, 63a1a0, 63a1e0, 4b1010 and 4b1040 were tied to their names.
`CEventLeaderQuitEnteringCarAsDriver` needed an empty user-declared destructor, as `CEventLeaderExitedCarAsDriver` did (#1549).
