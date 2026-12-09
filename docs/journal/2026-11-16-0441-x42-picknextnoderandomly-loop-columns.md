# 2026-11-16: x42, PickNextNodeRandomly's loop columns

**Done:** followed #2765's lead on 42de80 `CCarCtrl::PickNextNodeRandomly` (libGTASA puts the first loop's compare and
steps on the `for`'s column) and checked every local's DWARF location. Notes only; the draft is unchanged at 292 (210
masked) and its comment records the measurements.

**Learned:** the first loop's columns come from ARM loop-strength reduction (a counter + 1 replaces Loop in the one loop
with calls), so they back no different loop form or counter; loops 2 and 3's columns back Android's `for` header exactly
(symptom 2026-11-16-0441). All of the DWARF's locals are set in the draft. A do-while first loop reaches 249/95 masked but isn't
backed. The 0x30 missing bytes sit between loop 2's end and the first SwitchVehicleToRealPhysics, where the original
keeps FoundNewLink in bp and ours in bx.

**Next:** the requirement stays register colouring: Loop loaded once at the heads of loops 1 and 3, FoundNewLink in ebp,
and the `mov edi, edi` split at loop 3's top.
