# Automobile.cpp's small functions

#273 is 128 functions, so it goes in parts. This one takes what the classes on `main` already allow without new
headers: the door and component queries, the heli and plane orders, the fixes, the horn, the pops and the destructor, 59
functions, with four drafts.

- `sub_6a2390`, `sub_6a2470`, `sub_6A29A0`, `sub_6a3820`, `sub_6A3860`, `sub_6A3E60` and `sub_6A44C0` are
  `TellHeliToGoToCoors`, `TellPlaneToGoToCoors`, `ReduceHornCounter`, `PlayHornIfNecessary`, `SetBusDoorTimer`,
  `StopNitroEffect` and `KnockPedOutCar`, from what they write and where Android has them.
- `BILLS_EXTENSION_LIMIT` is Android's `static const float` in `Automobile.h`, and it's read from memory here, at
  `unk_870fd0`, where `ProcessControlCollisionCheck` writes the wheel ratios. The floats from `870fc0` on are this file's
  `static const` values, so the rest of the unit can name them as it goes.
- `FixPanel` loops over 4 panels and there are 3, the same bug Android's `SetBumperDamage` has a comment for.
- `pOldMatTexture` has to be a file static ([symptom](../decompiling.md#globals-and-constants-data)).
- `BoostJumpControl` here tests `m_aWheelRatios[0]` four times, and tests the horn rather than the jump. That's for the next part.

Left as drafts: `GetDooorAngleOpenRatio(uint32)`, `IsDoorFullyOpen(uint32)` and `IsDoorClosed(uint32)`, which set their
result ahead of the switch and again for `CAR_WINDSCREEN`, where ours folds the two, and `SetBusDoorTimer`, whose registers
didn't come. The same shape with a `true` in the windscreen case, `IsDoorReady(uint32)` and `IsDoorMissing(uint32)`, matched.

`sub_6B5750`, `sub_6B5770` and `sub_6B5780` have no references, and nothing says what class they belong to, so they stay
in asm. `sub_6a06f0` is `GetWheelScale`, which only `UpdateWheelMatrix` calls out of line, so it waits for that.
`CEventVehicleDamageCollision`'s four functions wait for `Events.h`.

Next: the tow functions, nitrous, the bus doors, boots and the damage setters.
