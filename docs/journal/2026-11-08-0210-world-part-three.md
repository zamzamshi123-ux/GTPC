# #174 part 3: World.cpp's line of sight, Process, explosions and the accident manager

The rest of `World.cpp`'s chunk, on top of #959 and #1018. Matched: `Process`, `TriggerExplosionSectorList`,
`ProcessLineOfSightSector` (`sub_56b5e0`, named by Android: `ProcessLineOfSight` calls it per sector), CSector's
implicit constructor (`dummy_564040`, which `WorldSectors_init` passes to the vector constructor; defining
`CWorld::ms_aSectors` emits it), `CheckBlockListIntegrity` (`nullsub_337`: Android's only empty `World.cpp` function
nobody calls, and nothing calls `nullsub_337`), and the `sub_56cde0`..`sub_56d050` run, which is Android's
`accident.cpp` (`CAccident` and `CAccidentManager`: `CTaskSimpleDead::ProcessPed` calls `ReportAccident`,
`CCarCtrl::GenerateEmergencyServicesCar` `ComputeNoOfFreeAccidents`), now in `src/Game/Core/accident.cpp`. PC's
`CAccident` has a default constructor and an empty destructor that the manager's array is built with.

Drafts: `GetIsLineOfSightClear` and `ProcessLineOfSight` (register and stack-slot allocation in the diagonal walk; the
code up to it is the original's), and `ProcessLineOfSightSectorList` (`sub_566ee0`, one dead `fld st(0)` the original
keeps).

PC's `Process` has a `CReplay::Mode == 1` branch around the collision passes (everything set in a safe position) and
no `CHID` calls. `TriggerExplosionSectorList` uses PC's barrier and ATM models, `gravity`, a reciprocal of the radius,
and out-of-line copies of `CMaths::Min`/`Max`, `CGlass::IsObjectGlass` and `CVector::operator*=`, which cl reproduces
from the same source in a function that big. `GetIsLineOfSightClear` and `ProcessLineOfSight` call `GetSector`'s
out-of-line copy (`407260`) for their first sector only, and cl does the same.

Learned (symptom files): an unused Android local kept a value on the FPU stack; `bool` getters of bitfields reload or
shift the flags where the member read doesn't; `--accept` wrote an alias to a label without its leading underscore.

Next: the drafts of all three parts. The line-of-sight pair might move with how the loop variables are declared, which
didn't help here; the sector list needs whatever keeps the hit vector's x alive.
