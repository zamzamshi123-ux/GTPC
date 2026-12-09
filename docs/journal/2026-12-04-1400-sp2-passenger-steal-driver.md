# 2026-12-04: stealing a car from the passenger side no longer kills the driver (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed a bug where stealing the car from the passenger side while holding the throttle and/or
brake button would kill the driver, or briefly resurrect them if they were already dead" (SilentPatch for GTA SA, MIT,
by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CTaskComplexEnterCar::CreateNextSubTask` (TaskCar.cpp).

**Cause, in our source.** After `TASK_SIMPLE_CAR_GET_IN`, a player getting in as the driver with the throttle or brake
held all the way leaves the door swinging instead of closing it. If that's the front passenger door of a car with a
driver, the driver gets a dragged-out event and a task to leave: `CTaskComplexLeaveCarAndDie` when
`pDriver->IsAlive()`, `CTaskComplexLeaveCar` otherwise. That's the wrong way round: the other place that makes the
same choice, after `TASK_SIMPLE_CAR_CLOSE_DOOR_FROM_INSIDE` (the door closed, the usual case), gives the leave-and-die
task to a dead driver (`!IsAlive() || m_nHealth <= 0`). So with the pedal held, a live driver got out and died, and a
dead one got out walking. The original has the same test (`test al, al` / `je` at 63f576), which SilentPatch turns
into `jne`.

**The change.** Under `#if defined(GTA_FIXES)`: `if (!m_pTargetVehicle->pDriver->IsAlive())`, as SilentPatch has it.

**Checked** by reading only: the two branches and the original's bytes at 63f572-63f576. It wasn't played: the steal
needs a car with a driver, the player at its passenger door and a held pedal, which the headless scene doesn't give.

**Next.** #5007's list.
