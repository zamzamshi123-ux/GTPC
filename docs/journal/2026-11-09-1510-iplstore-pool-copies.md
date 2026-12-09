# 2026-11-09: The CPool copies IplStore.cpp emits (#7)

**Done:** after #1231, the template copies IplStore.cpp already emits from `Pool.h`. Nine match: `CPool<IplDef>`'s
`~CPool` (405960), `Delete` (405a20), `??_G` (405a60), `Flush` (4049c0), `GetIsFree` (404940) and `GetReference`
(404950), and `GetJustIndex` of IplDef (4047e0), CDummy (404820) and CBuilding (404890). Three are equivalent, moved by the
crack with only their flag reads' base and index differing: `CPool<CObject>::GetSlot` (404870), and `CPool<IplDef>`'s
constructor (405900) and `New` (4059b0).

**Left:** `sub_404A10` (CRect's constructor, which IplStore.cpp doesn't emit) and the rest of #7.
