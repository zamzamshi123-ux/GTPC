# 2026-11-09: what was free in Automobile.cpp, the small end

**Done:** 13 of the 26 functions left in #273 were claimed, smallest first, and 11 match. The chunk's edges:
`CVehicleModelInfo::IsCompDamageModelAvailable`'s copy (`6a0720`), and three functions at the end of the range that are
Bike.cpp's (`6b5750` `cHandlingDataMgr::GetBikePointer`, `6b5770` `CVehicleModelInfo::GetSteerAngle`, both inline copies
by their bytes and the symbols Bike.cpp already emits, and `6b5780` Android's `GetBikeAtomicObjectCB`, Bike.cpp:77), accepted
in `src/Game/Vehicles/Bike.cpp`. Then the drafts `SetBusDoorTimer` (Android's text), `GetDooorAngleOpenRatio`,
`IsDoorFullyOpen` and `IsDoorClosed` (uint32), `GetTowBarPos`, `DoHoverSuspensionRatios` (Android's text) and
`SetDoorDamage`.

**Learned:** four symptoms of the same time: a case that assigns the default's value keeps its own block when every case
assigns and breaks; `cond ? A : B` into a `uint8` moved `SetDoorDamage`'s registers everywhere, where an `if`/`else`
matched; a `bool` inline returning `flags & mask` without `!= 0` gives `test` / `setne`; a float assigned after an early
return test, not before. Two drafts had Android's own text as the fix, so try it first even when a draft says otherwise.

**Decided:** `ProcessSwingingDoor` (one product's operands in the last DotProduct, the x87 family of
docs/symptoms/*x87-operand-order-follows*) and `PlaceOnRoadProperly` (the rear's HeightFound kept on the x87 stack)
stay drafts, with what was tried in their comments.

**Next:** the 13 bigger functions of #273, still free: MakeTyresMuddySectorList, ProcessEntityCollision,
ProcessControlInputs, the constructor, UpdateWheelMatrix, UpdateMovingCollision, ProcessBuoyancy, ProcessSuspension,
HydraulicControl, VehicleDamage, ProcessAI, ProcessControl and PreRender.
