# 2026-11-22: #3751 (inl2) CTaskComplexLeaveCarAndDie's three inline in TaskCar.h, paid with Android's TaskAnims.h classes

**Done:** CTaskComplexLeaveCarAndDie's constructor, Clone and GetTaskType are inline in TaskCar.h, as Android's
TaskCar.h:871-881 has them. TaskBasic.cpp, which constructs one in CTaskComplexDieInCar::CreateSubTask, is now the first
object with their copies (62f1a0-62f270), as in the original. The vtable (86dd00) and Clone's EH data (897d60) sit
among TaskBasic.cpp's in config/data/, so those rows, the five matched rows and their labels moved from TaskCar.csv to
TaskBasic.csv. The move cost 10 symbols ahead of every Camera.cpp key and flipped 51a740 (gHCM 14 to 24 mod 64; it
keeps at 0-2 and 7-19). It's paid with declarations Android's headers have and ours lacked:
- in TaskAnims.h, the five classes CTaskSimpleHitFromBehind, HitWall, HailTaxi, HailTaxiAndPause and Detonate (Android's
  :377, :600, :660, :858, :934), 34 symbols each. The first two were defined in TaskCollisionResponse.cpp, the one file
  that uses them (652ee0, 652f90), only to keep them out of EventHandler.cpp's count (#1157); they're gone from there;
- `CTaskSimpleRunNamedAnim::GetBlendDelta` (TaskAnims.h:144), `CTaskComplexGoToPointAiming::SetMoveState` and
  `GetMoveState` (TaskGoTo.h:218-219), `CTaskComplexGoToPointAndStandStillAndAchieveHeading::SetMoveState` (:660),
  `CTaskComplexGotoDoorAndOpen::CreateSubTask` (:1705-1706) and `CTaskSimpleCarDrive::GetVehicle` (TaskCar.h:1338), all
  bodiless and in libGTASA's DWARF too.

With the move that's 189 symbols, -3 mod 64, in the units that read all three headers: Camera.cpp's gHCM is at 11.
PedGroup.cpp's key, CTaskComplexSequence's constructor in TaskBasic.h, comes before all three headers, so it doesn't
move. train.cpp reads only TaskCar.h, +11. `link7.py --compare` on main a7128f7c6 (after #3785): COMDATs from another
object 1,112 to 311, functions out of place 908 to 897. No byte changed; every gate passed.

**Learned:** a payment doesn't have to be in the moved header, only in headers the same fragile units read: what counts
is the move plus the payment mod 64 at each key. An in-class task class with a constructor and two inline bodies is 34
symbols, so whole Android classes we lack are a large backed pool that header-pool.py's per-declaration costs
understate. Task.h's `ABORT_PRIORITY_*` are `#define`s where libGTASA's DWARF has an anonymous enum in CTask (Task.h:195,
checked with llvm-dwarfdump; our comment says "not in the DWARF"). Writing the enum, with `CTask::` where Android
qualifies it, costs 4 ahead of PedGroup.cpp's key, which takes it from 3 to 7 mod 64 (0-5 keep), so 5f8180 flipped and
it stays a define here. Also: `link7.py --nonmatching --check` recompiles from src/, so don't edit src/ while the gates
run: an edit made then failed it with Camera.cpp's 51a740 bytes
([symptom](../symptoms/2026-11-22-0320-a-header-move-is-paid-by-androids-classes-in-a-header-the-same-units-read-after-every-key.md)).

**Next:** the next strays of `link7.py --compare` (#3751): what's left is mostly Pad.cpp's
UserTrackSkipButtonJustPressed, the bank loaders and CPools::Save/Load, which Android's files don't back moving.
