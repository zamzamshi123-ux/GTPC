# 2026-11-15: #2498's dropped inline copies back, header counts balanced (copies13)

**Done:** 12 of the 13 copies #2498 left in asm are matched with no pad and no count-fragile function moved:
40ef90, 411580, 4a1390, 4a13a0, 447010, 54e8c0, 54e8d0, 59f040, 5531a0, 5531b0, 5dab80, 5dab90.

- Cheapest form, measured with `il-dump.py`: a body for a declared function in the header costs 2 symbols in every
  unit that reads it, a new in-class getter 3 (2 static), a bare declaration 1 (+1 per parameter), and an `inline`
  definition in the one .cpp that emits the copy, behind the header's declaration (#1304's form), 0 outside that file.
  So 4a13a0 (Camera.h already declares GetOldMatrix) and 447010 (Vehicle.h declares GetVehicleUpgradeArray) cost
  nothing anywhere, nor do the two CollisionFloat helpers (40ef90, 411580), now defined in ColModel.cpp and ColStore.cpp
  only. All of these, and the declared-only accessors below, are tagged FAKEMATCH (#2103): the body's place is the
  count's choice.
- What's left adds declarations: Placeable.h 2 (GetNext, GetLastInList1), World.h 1, VisibilityPlugins.h 2,
  PC_GrassRenderer.h 4 (Android's constructor and destructor). They are paid for with members our headers have and the
  DWARF doesn't: alignment-only `_pad` members where the DWARF has no member in the gap: Vehicle.h's three (_pad4af,
  _pad4b5, _pad585), autopilot.h's two (_pad42, _pad96), Ped.h's four (_pad485, _pad71b, _pad755, _pad77a), and with
  formation.h's two anonymous enums the DWARF has (MAX_NUM_PEDS, MAX_NUM_POINTS, +4 in PedGroup.cpp only, ahead of
  TaskBasic.h:691). Net against main: PedGroup.cpp 0, Init_overlay.cpp 0, Camera.cpp, Stats.cpp, shopping.cpp and
  EventHandler.cpp -6, ControllerConfig.cpp -2, all inside the windows measured below.
- Each unit has headers only it reads among the fragile ones (`build/c13/unitset.py` groups every header by the
  fragile units that read it), so a unit can be moved alone; shopping.cpp's LoadStats (49b6a0) is a seventh
  count-fragile unit, and its window (bad at main -1 and -2) is what ruled out balancing with Vehicle.h and
  autopilot.h alone.

**Left:** 6a0590 `CDoor::RetAxes`: its door.h declaration is +1 in Camera.cpp, Init_overlay.cpp, Stats.cpp and
shopping.cpp, and Init_overlay.cpp fails at +1 with nothing left that frees one symbol there alone (Frontend.h's
alignment pads are #2544's). With one more Init_overlay-only free, or once Init_overlay.cpp sits elsewhere in its
window, it is one line in door.h and `orien[Door[...].RetAxes()]` in Automobile.cpp (#2498's commit 2408501c3).

**Learned:** `--flags /FI` pad sweeps aren't uniform shifts (symptom 2026-11-15-0141); top-of-file pads are.
(Retracted in 2026-11-15-0845: the sweep wrote every N to one `/FI` path, and the cache key before #2572 didn't cover
its contents. `/FI` is a uniform N + 1 shift.)

**Next:** with #2544 (Camera.cpp -5, Init_overlay.cpp -7) this branch's Camera.cpp -6 makes -11, outside -1..-10:
whichever lands second needs Camera.cpp moved by +1..+6 or -4..-6. Ped.h, Vehicle.h and autopilot.h have no
alignment pads left; copped.h's two (Camera.cpp and PedGroup.cpp only) are unused.

**Update (after #2544 landed, merged origin/main 01b494a0e rather than rebasing):** #2544's Frontend.h (-9) and
VehicleModelInfo.h (IncreaseNumTimesUsed's body +3, GetClump -4, SetFlag/ClearFlag +4) flipped two units here:
Camera.cpp's 518500 (symbols from Frontend.h on -5 against this branch, -11 against the old base) and Stats.cpp's
55a780 (+5 after VehicleModelInfo.h, onto 63, a bad count). Measured with pads inserted at the change's place, not at
the top (`sweepat.py`): Camera.cpp then matches at +2..+11 and +13 (+1 fails 518500, 0 fails 518500 and 51a740),
Stats.cpp at +1, +2, +4, +6, +7, +10..+12 and +14. Bike.h is read by Camera.cpp, Stats.cpp and EventHandler.cpp among
the fragile units, and the DWARF (and Android, Bike.h:131) declare `void RemoveOnBikeAnims(CPed *);`, which our CBike
lacked: that one declaration is +2 in all three, and every count-fragile function matches. Headroom left: Camera.cpp
0 down / 9 up, Stats.cpp 0 up / 1 down.
