# In an EH function a getter passed to an inline constructor keeps a temporary

Family: classes

**Symptom:** in a function with exception handling, an event built on the stack from the ped's damage fields (`CEventX
event(ped.m_nDamagedPieceType, ped.GetDamageImpulseMagnitude(), (CPed *)ped.GetDamageEntity(), ...)`) stores one of the
getters' results to a low frame slot and reloads it for the push (`mov ecx, [esi+0D8h]; ...; mov [esp+14h], ecx; ...;
mov edx, [esp+14h]; push edx`), where the original loads it straight into its push register. The extra `$T` sits in the
sorted frame's first slot, so most of the function's other locals are 4 bytes off too, and the registers of every
event's arguments turn.

**Try:** the members, `ped.m_fDamageImpulseMagnitude` and `(CPed *)ped.m_pDamageEntity`, as Android's own
`CEventVehicleCollision` in the same function reads them. An inline getter's result given to an inlined constructor's
parameter is a front-end `$T` in an EH function (as 11-15-0704's bool parameter is); a member read isn't. libGTASA's
DWARF backs it here: no `CPhysical::GetDamageImpulseMagnitude` or `GetDamageEntity` is inlined in any of the event
blocks (3454-3635), where it lists both elsewhere in the function and lists one-load inlines like `GetPedType` inside
those blocks. In `CCollisionEventScanner::ScanForCollisionEvents` (604500) this took 224 masked instructions to 1 (with
the dead flag block of FAKEMATCH #2755 for another gap); the one left was a store order. Check `private:` first: an
accessor of a private member can't be replaced this way (6513a0's `GetAnimId`).
