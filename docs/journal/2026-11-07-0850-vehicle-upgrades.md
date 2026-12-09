# CVehicle's upgrade functions

The second part of #22: 20 functions, everything about upgrades in `Vehicle.cpp` other than `AddUpgrade` and
`AddReplacementUpgrade`, which inline `SetComponentVisibility`, so they wait for #914 to bring it in.

- `SetVehicleUpgradeFlags` and `ClearVehicleUpgradeFlags` are `if` chains here, hydraulics first, where Android has a `switch`.
- The bass test in `SetVehicleUpgradeFlags` starts at 1, with its early return, then 0 and 2.
- The upgrade callbacks compare with the argument on the left, and `RemoveVehicleUpgrade` and `AddVehicleUpgrade` keep the linked
  upgrade's id in `id` and test for a replacement the same way round both times.
- `sub_6d3450` is Android's `CopyObjectsCB`, and `unk_c1cb58` its `gpClumpToAddTo`.

`Vehicle.cpp` and its `config/` files are new on this branch as well as on #914's, so the two need putting together.

Next: the rest of the small functions, those that need `m_eDoorLockState`, the bomb members and the winch.
