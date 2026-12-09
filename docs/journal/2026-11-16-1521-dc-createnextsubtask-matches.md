# 2026-11-16: dC, CTaskComplexEnterCar::CreateNextSubTask matches; FlyingControl notes

**Done:**
- **63e990 `CTaskComplexEnterCar::CreateNextSubTask` matches** (FAKEMATCH #2862, two parts). The GO_TO_CAR_DOOR case
  has the !HasAchievedDoor FINISHED as the `else` of `if (p->HasAchievedDoor())` round the rest (44 -> 8 masked). The
  eight FINISHED-only cases are separate bodies in Android's order, with WAIT_UNTIL_PED_OUT_CAR ahead of
  SET_PED_IN_AS_DRIVER (8 -> 0). That replaces x3's invented order and grouping. HasAchievedDoor's copy (63a0d0) still
  matches.
- 6d85f0 `CVehicle::FlyingControl`: unchanged at 64. A note in its comment says why fLimit stays and what the colour
  log asks of nType.

**Learned:**
- The rotor gap x3 measured (one pick missing between the door-not-ready FINISHED arm and 63ed39) and the early
  !HasAchievedDoor pick are the same arm. Moving it to the end of the case fixes 63ed39 on. Writing it twice
  (early test plus wrapper) folds away before colouring.
- Duplicating a block that makes no scratch pick, such as the door-ready arm, gives identical code.
- Every grouping of the eight cases is 3-300 instructions off (254 tried). Android's single label list is 2488 bytes
  off, and Android's order of separate bodies is 4 bytes off (the jump table's slots for 0x32c and 0x33d).
- FlyingControl: fLimit isn't in the DWARF, but writing the product twice is worse (66). In the colour log, pPad's
  pieces take edi because the picker tries edi first. nType's long range is dropped at -187.

**Next:** 6d85f0 needs an nType range that keeps edi ahead of pPad. Kit: `.wt/dC/build/dC/` (rv.py scores variants
with rank-drafts, picks.sh logs a variant's picks with the rothook and restores the C2).
