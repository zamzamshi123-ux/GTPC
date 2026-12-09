# CanPedDuck, AddBlood and AddWood out of drafts

**Done:** `CTaskSimpleDuck::CanPedDuck` (692610, #266) matched with `IsWeaponFlagSet(WEAPONINFO_CROUCHFIRE)`, Android's
form, for the bitfield. `Fx_c::AddBlood` and `AddWood` (49eb00, 49ee10, #75) matched with the camera distance's squares
written y, z, x, which is a FAKEMATCH (#1587).

**Learned:** a batch of quick diffs over the 115 game drafts scoring 0.90 to 0.995 (under 1000 bytes): most of what's
left there is scheduling (an integer load on the other side of an `fld`), commutative load order and lea base/index
order, none of which moved with declaration orders. `IsPathToDoorBlockedByVehicleCollisionModel` (651210) and
`CTaskComplexFollowNodeRoute::CalcGoToTaskType` (66ebe0) are one base/index byte each.

**Next:** the drafts with a size difference, where the source structure is what's off.
