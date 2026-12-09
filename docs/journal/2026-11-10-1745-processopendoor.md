# 2026-11-10: CVehicle::ProcessOpenDoor matches

**Done:** `CVehicle::ProcessOpenDoor` (`6d56c0`, #22) matches, from Android's source with PC's differences:

- no `default:` in the door switch, and the door cases in the order left front, left rear, right front, right rear;
- `CVehicleAnimGroupData::ComputeProcessDoorTimes` is called, not inlined: its out-of-line copy is `dummy_645630`
  (in TaskCar.cpp's range, reading `m_vehicleAnimGroups[group]`'s start and stop times), which cl calls here on its own;
- the pull-out case is a switch on the anim group (a byte table), and the jump-out and rolling-close cases set their
  door times in a switch on the group (STD, LOW, TRK, RUSTLER, COACH, CONVERTIBLE, MTRUCK, STD_HIGH, BFINJ), leaving them
  unset for any other group ([symptom](../decompiling.md#what-the-code-does-game));
- the jacked and fall-out ratios multiply by `1.0f / 0.3f` (the constant is 3.3333333, at 859f60), and the jacked case
  comes right after the get-out one;
- the rolling close door's ratio has an end time of its own (0.2, where Android's divides by 0.15).

**Decided:** the six anim group ids AnimManager.h doesn't name are in a file-local enum in Vehicle.cpp, with Android's
names. Adding them to `AssocGroupId` in AnimManager.h moved two registers in `CStats::FindCriminalRatingString`
(Stats.cpp's #1259 pad), so they can move there once that pad is retuned. The door time indices went into
VehicleAnimGroupData.h, which flipped nothing.
