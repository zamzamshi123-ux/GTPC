# 2026-11-17: 2862c, CTaskComplexEnterCar::CreateNextSubTask (63e990): backed forms swept, a third departure tagged

**Done.**
- Notes only. 63e990 still matches with both #2862 parts. A dated line in the function's comment lists what was tried.
  A third FAKEMATCH (#2862) site now marks the aborting switch's case order, which was untagged. Android writes the
  SET_PED_IN pair (SET_PED_OUT) first, and with that order the function is one scratch turn off at 63e9ed (edx against
  eax, 4 bytes).
- Swept on Android's early `if (!p->HasAchievedDoor())` form (64 bytes off): Android's 25 `== true`/`== false` tests
  one at a time, both ways round; 17 equality compares written constant-first; bSkipAlignAndGoOn declared after the
  early-out, before the door-ready test, or before `p`; and `if (!ok) { FINISHED; break; } else { ... }`. Everything
  stayed at 64 or 67.
- Android's single label list for the eight FINISHED-only cases, tried at each of the 12 places in the switch, is
  2488-3032 off. It's 0xd25 bytes long against the original's 0xfe0. Android's FALL_AND_GET_UP `return
  CreateFirstSubTask` and its `pNextSubTask =` vehicle test, in every combination with the two forms, are 2488-2748 off.
  The whole second switch in task-number order is 2024 off, and in reverse order 2808.
- Eight separate bodies in Android's order, with SET_PED_IN_AS_DRIVER or WAIT_UNTIL_PED_OUT_CAR moved to each of the
  8 places: only the current order (... SET_PED_IN_AS_PASSENGER, WAIT_UNTIL_PED_OUT_CAR, SET_PED_IN_AS_DRIVER) is exact.
  WAIT_UNTIL_PED_OUT_CAR ahead of SET_PED_IN_AS_PASSENGER swaps the two FINISHED stubs (63eb5b and 63f89c). That
  corrects the issue's "also exact with it before SET_PED_IN_AS_PASSENGER".

**Learned.**
- In this function the rotor turns come from the order of the arms in the source, not from tree numbering. The
  constant-first and `== true` levers (#2983, #2990) renumber C2's temporaries but give no pick here.
- Android's single label list isn't evidence against separate bodies, because clang merges every FINISHED tail into
  one tail call. The order of the eight is the invented part.
- Android's order for the aborting switch with Android's order for the eight is 8 bytes off. The two turns add up, so
  neither order puts the other right.

**Next.** A form that gives the two FINISHED stubs their slots without the order: something that changes which body
the cross-jumper keeps. Scripts (scratch only, not kept): one variant per try-func run, scored by "N bytes differ".
