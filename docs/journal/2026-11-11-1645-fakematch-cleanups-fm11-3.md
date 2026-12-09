# FAKEMATCH cleanups, fm11's third batch

## Done

- #873, its third part only: CTaskComplexSmartFleePoint::CreateSubTask (65be80) no longer falls from
  TASK_COMPLEX_SEQUENCE into TASK_FINISHED. `else pSubTask = NULL;` after the run test, then `break`, matches (the
  constant at the join is an assignment in that branch); both the explicit else and the TASK_FINISHED case are forms
  Android's task code uses elsewhere. Android's own form, with neither, is 129 bytes off, and the `break` alone 1 byte.

## Left

- #925: an empty `case 0:` beside `case 1:` matches too, but reads no better than the one-case switch, so it stays.
- #984's LeaveCarAndWander ||: seven forms, 62 to 93 bytes off.
