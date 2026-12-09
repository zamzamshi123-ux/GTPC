# 2026-11-09: nine of Events.cpp's AffectsPed overrides (#36)

**Done:** from Android's source, 7 `AffectsPed` overrides match:

- `CEventPedCollisionWithPed` (4acb10)
- `CEventBuildingCollision` (4ad070)
- `CEventPotentialWalkIntoVehicle` (4ae420)
- `CEventSexyPed` (4aef00)
- `CEventAttractor` (4af4b0)
- `CEventVehicleCollision` (4b2ee0)
- `CEventPotentialWalkIntoObject` (4b4950)

Two more are drafts: `CEventGunShot` (4b2cd0) and `CEventPotentialWalkIntoPed` (4ae800), each off only in where one epilogue goes.

`TaskCollisionResponse.h` gets Android's accessors on `CTaskComplexWalkRoundCar`, `CTaskComplexWalkRoundObject` and `CTaskComplexHitPedWithCar`. `SetNewVehicle` (654290) is only declared, since #257 has it. `CEventPotentialWalkIntoVehicle` reads the go-to target through `GetTarget()`, not Android's friend access to `m_vTarget`, which would have needed a new declaration in `TaskGoTo.h`.

**Learned:** the two symptom files: a negated dot product, and where a final `if`/`return true` puts the first `return false`.

**Next:** the rest of #36's `AffectsPed` overrides; `CEventDeadPed` and `CEventGunShotWhizzedBy` are older drafts.
