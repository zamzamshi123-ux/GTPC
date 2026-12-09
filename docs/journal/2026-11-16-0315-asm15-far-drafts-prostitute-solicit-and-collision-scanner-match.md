# 2026-11-16: asm15, the game drafts more than 60 masked instructions off: two match

**Done:** ranked the game drafts with `tools/rank-drafts.py` and took those over 60 masked instructions, leaving out live
claims (Vehicle.cpp, Automobile.cpp and carctrl.cpp for zsrv; Camera.cpp's big functions for SalihOPP; WaterLevel.cpp
and the audio for zyqvolt). Each was worked from its first difference. Two now match.

- **6669d0 `CTaskComplexProstituteSolicit::ControlSubTask`** (64 masked to 0, FAKEMATCH #2754). Two gaps:
  - The quit path. The original's failed pad path goes straight to the `= 8000` store and its PROS_01 block has no
    `test bl, bl`; Android's else-if chain keeps that second pad test (cl 13 threads only from a block testing the same
    operands) and gives the constant 3000 iRand's `ebp`. The pad test nested (`if (bPadQuitPressed) { if (...) ...;
    else m_iShagTimeLeft = 8000; } else if ...`) gave both: 64 to 50.
  - The turn force's offsets. The original stores each difference after its `fsub` and pushes it from memory. With
    the subtraction in each arm (`c ? a.x - v.x : b.x - v.x`) the difference has two definitions, isn't forwarded
    into its push and goes through a slot: 50 to 0, with the original's 0x30 frame. Named `fY`/`fX` locals give the
    same bytes, but the DWARF has none, so they aren't used.
- **604500 `CCollisionEventScanner::ScanForCollisionEvents`** (224 masked to 0, FAKEMATCH #2755). Three gaps:
  - The ped, object and building events read `ped.m_fDamageImpulseMagnitude` and `ped.m_pDamageEntity`. With the
    getters, cl 13 keeps the impulse in a front-end `$T` (an EH function, the inlined constructor's float parameter),
    which sat in the sorted frame's first slot and turned every event's argument registers. libGTASA's DWARF has no
    such getter inlined in any event block, so this is evidence, not a tag. Alone, 224 to 117.
  - The player's last hit-speed arm: the original keeps three tests and a dead store of `&pVehicle->m_vecMoveSpeed`.
    A dead flag block with live code using the pointer twice (11-15-1112's late-folded reader) gives the store, the
    tests and the slot: to 1. An `if (0)` escape of a pointer local gives the store but a slot of its own.
  - The door sound arm stores `vol` before `nLastDoorSoundEvent`, the other way round from Android: to 0. Tagged, as
    libGTASA's rows don't order the two.

**Left, with why** (each is a draft, unchanged):

- 40c6b0 `CStreaming::ConvertBufferToObject` (105): `size` (prio 138) coloured before `pStream` (82); the original
  needs `pStream` first. libGTASA's columns put the size's shift on `memInfo.length`'s line (1629:24), but the forms that
  give that copy were measured before (120 against 148 normalised).
- 457410 `CPickup::Update` (279): `this` in `edi` where the original has `ebx` from the prologue, and the layout
  follows from a register edge block; 147 masked with registers and stack masked.
- 6513a0 `CTaskUtilityLineUpPedWithCar::ProcessPed` (293): the pAnim/tv1778 colouring tie. `GetAnimId`'s member is
  private, so the member-read lever doesn't apply.
- 45f380 `CReplay::PlayBackThisFrameInterpolation` (65): the outer loop is rotated where the original's isn't (its
  head is aligned with `lea esp, [esp]`, cl's own padding for an unrotated loop head).
- 4629e0, 5dad00, 5d9900, 714650: their recorded gaps (a layout chain no pull reaches, the loop optimiser's pointers,
  helpers inlined where the original calls them, scheduler nodes) had no new lever; nothing compiled beyond a diff.

**Learned** (three symptom files):

- A difference subtracted in each arm of a select is stored before the call (two definitions, no forwarding).
- A bool test the original's failed path skips is a nested `if`.
- In an EH function, a getter passed to an inlined constructor keeps a `$T`; the member read doesn't.

**Next:** the member-read lever may fit other EH drafts whose argument registers turn round event or task
constructors: look for a low-slot `$T` stored and reloaded just before the pushes.
