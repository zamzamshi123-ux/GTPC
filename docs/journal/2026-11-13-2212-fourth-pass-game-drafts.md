# 2026-11-13: fourth-pass techniques (U2-U5) on game drafts (u45)

**Done**

- `CTrain::ProcessControl` (6f86a0, train.cpp) matches (FAKEMATCH #2323). ch27 had it at the two average-speed x terms
  (three named locals short, U4). A reference local for the wheel height's col model turned the move speed's term; two
  more for WagonLength's bound-box corners (`const CVector &vecMax`/`&vecMin`) turned the turn speed's. Other single
  references (the bound box, the front position's col model, after the line) don't move the numbers, so which locals the
  original had is still open. That's the reason for the tag.
- `CTaskComplexKillCriminal::ControlSubTask` (68e950, TaskPolice.cpp) went from 3378 bytes to 2, by reading the asm
  statement by statement (the 0x42 bytes that were missing were real statements):
  - the !IAmDriver arm sets the kill task once at its start (U5's shape), which gives 0x100 its register (symptom
    2026-11-13-2133);
  - both evacuate tests go through DirToTarget;
  - the response type is stored in each arm of an if/else;
  - stopDist starts at 16 and is replaced for bikes;
  - the missions are tested 55 then 54;
  - the passenger count is tested `> 0`;
  - CreateSubTask's TASK_FINISHED case has Android's `pSubTask = NULL;` (the inlined copy gets its own `xor edi, edi`;
    the out-of-line copy still matches).

  Left: one `lea edx` that's eax in ours.
- Notes added to these drafts' comments (no change in code):
  - PickNextNodeToChaseCar (426ef0) and GenerateOneRandomCar (430050): no U3 xor in either;
  - GetIsLineOfSightClear (5f5a30): the reference-local tries;
  - ProcessLookAroundCam (45d760): the CamPos sum's y and z;
  - FindWeaponLockOnTarget (60dc50): pBestTag's NULL moved ahead of the search;
  - PreprocessHierarchy (4c8e60): the second loop's zero register.

**Learned**

- Compare the masked instruction sequences before probing: 68e950 looked like 3378 bytes of registers, but it was 76
  instructions off, and most of those came from a few statements.
- The logging compiler's first run in a fresh worktree hung while setting up its wine prefix: `rundll32 ... PreInstall`
  never ended and wineboot was defunct. Copying the worktree's own `deps/wine` to `build/logging-cl/wine` (without
  `server-lingers`) fixed it. Run it with `/IZ:<wt>/src /IZ:<wt>/deps/rw36/.../include/d3d9` for game units.

**Next**

- 68e950's last 2 bytes: the allocator gives the first AddEvent's `$T` for `&event` eax at a tie with edx.
- 6f86a0: find the original's three locals. Other reference locals ahead of line 807 are the candidates.
