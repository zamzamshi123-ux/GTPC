# A ret row at the closing brace is a return per path; a shared `return var;` has a row of its own

Family: tools

**Symptom:** a function returns from several places in our text and from one in Android's (or the other way round),
and the bytes alone can't say which the original had.

**Try:** read the ret's row in libGTASA (`tools/lines.py ... --cols`). r15c clang gives a return per path the row
of the function's closing `}`, and one shared `return var;` a row on its own line at the statement's column. Seen:

- the CreateSubTask switches (#3417): the final return has its own row (TaskAttack.cpp:8939:5, TaskCar.cpp:4968:5),
  so one `return pSubTask;`, not `return new X;` per case;
- `CTaskComplexEvasiveStep::CreateNextSubTask` (6534f0): the shared return's row is 282 [5], and the DWARF names the
  local `pNextSubTask`;
- `CTaskComplexCopInCar::CreateSubTask` (68c9e0): the last row is at `}` and the DWARF has a `task` local per case, so
  a return per case:

  ```cpp
  case CTaskTypes::TASK_SIMPLE_CAR_DRIVE:
  {
      CTaskSimpleCarDrive *task = new CTaskSimpleCarDrive(m_pCopVehicle, NULL, false);
      return task;
  }
  ```
- `CPed::DoesLOSBulletHitPed` (5f01a0, #3425): the ret row is at `}` (:310) with no row for Android's `return result;`; returns per
  path matched with 0 hunks and cl's bytes:

  ```cpp
  if (m_nPedState != PED_FALL)
  {
      if (colPoint.GetPosition().z < vec.z)
          return 1;
      else if (colPoint.GetPosition().z < vec.z + 0.2f)
          return 2;
      else
          return 0;
  }
  return 1;
  ```

- `CTaskComplexDriveFireTruck::ControlSubTask` (65b1e0, spl, #3461): the guard assigns where Android returns early.
  Spliced into Android's file, every form (our assignment, `return CreateFirstSubTask(pPed);` with the else-if chain,
  Android's early return with an `if`) gives the same 224 bytes and DWARF, so only the epilogue's row (`mov r0, r4;
  pop`) decides. r15c puts it on the final `return pReturnTask;` only when the function has that one return; any early
  return moves it to the closing brace, column 1. libGTASA has it at 1343:2, the return's column at one tab, so ours
  stays, with a comment:

  ```cpp
  CTask *pReturnTask = m_pSubTask;
  if (!pPed->m_nPedFlags.bInVehicle || !pPed->m_pMyVehicle)
  {
      pReturnTask = CreateFirstSubTask(pPed);
  ```

The phi's copies on line 0 that per-path returns leave aren't proof of merged arms by themselves (c4c).
