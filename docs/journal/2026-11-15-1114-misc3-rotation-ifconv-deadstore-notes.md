# 2026-11-15: misc3, three drafts #2617 left (rotation, if-conversion, a kept dead store)

**Done:** notes only; none of the three moved.
- 45f380 `CReplay::PlayBackThisFrameInterpolation`: read `loop_rotate_latch_ok` and `loop_rotate_header_exits` in
  C2 and ran ten loop forms through the rot.py logging patch. All were rotated (`S`). A switch-bodied loop always gets
  an empty latch. The jump table between the header and the latch, and case 0's tail just before it, rule out
  the empty-latch refusals. With rotation switched off in C2 the loop head becomes the original's, but the function
  is only 309 -> 304 normalised instructions off, so the rest of the 2550 bytes (ScaleAll inlining, edi's -1, the
  pool handle's save) is the real gap.
- 612f90 `CPopulation::ChooseCivilianOccupation`: stage 1's checks (already in symptom 2026-11-14-1156) only fail for a
  second jump into the fall-through arm or to the taken label. The original's arms hold nothing else and its only
  other nearby jump (the outer loop's guard) goes to the flag test, so the second jump must be one cl removed after
  stage 1.
- 604500 `CCollisionEventScanner::ScanForCollisionEvents`: the kept dead store is `mov [esp + 28h], ebx` with
  ebx = &pVehicle->m_vecMoveSpeed. An empty body, `vecHitOffset = pVehicle->m_vecMoveSpeed;` and a reference bound to
  it don't reproduce it. libGTASA has no row for fMinVel (both statics are equal, so clang folds the select), so only
  PC's asm backs the if/else #2617 wrote.

**Learned:** symptom 2026-11-15-0323 gains a paragraph on switch-bodied loops.

**Next:** 45f380's gap is ScaleAll's inlining and the register/EH-state choices, not the loop shape. 604500 needs a
body cl 13 can't prove dead whose only trace is a pointer store into the temporaries' area.
