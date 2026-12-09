# 2026-11-15: nine close game drafts read against tonight's exact C2 rules (fresh2)

**Done.** I took the top unclaimed drafts of `tools/rank-drafts.py --part Game` on 68df7b220: 5d8980, 4e7990, 5ea220,
627600, 629920, 72cae0, 70e1c0, 70e2d0 and 695090. For each I worked out which of tonight's exact rules decides its
gap, ran that rule's kit or a few variants, and put the reading at the top of the draft's comment. None matches.
There are two text fixes backed by libGTASA. Each gives the same code as before.
- 72cae0 `CWorldScan::ScanWorld`: the four nested `if (delta test) { if (temp test) ... }` blocks are one
  `&&` line each in libGTASA's rows (`tools/line-diff.py` flagged them as differences of ours alone), as Android writes
  them. With `&&` the code is the same, and the rows now agree.
- 695090 `CTaskComplexFollowPedFootsteps::ControlSubTask`: the DWARF's inlined `CTimer::GetTimeInMilliseconds` sites
  (1084, 1129, 1138) and the column offsets give the LOS test as `if (CTimer::GetTimeInMilliseconds() - m_LastLosTime >
  ms_iLosFreq)`, with the store reading the timer again. newtime is set right before `deltatime = newtime - m_LastTime`.
  The code is the same, as cl's value numbering makes one load of each pair.

**Learned.**
- 629920: the 7 masked instructions are one statement's place. The original works out `currentCombo` in the chainsaw
  test's block, before the audio call, which cl can't do from a later statement. Writing it there gives that shape. By
  #2451, though, pPed's colour priority then rises from 31 to 44, above tv1182's 41, so pPed takes ebp and the whole
  function's registers turn (97 masked). The original's pPed stays in ebx.
- 5ea220: the commute log ranks w.z $21 above n.z $18, so ours loads w.z first. The original needs the z product's
  numbers the other way round while x and y stay as they are, so no count shift can do it. Only the order in which the
  split members get their numbers can.
- 627600: by the line table, FIXED_FWD/FIXED_BAK aren't between AI_SIDE and AI_FWD_BAK in the original. Moving them to
  the top doesn't change the merge. In the original none of the three `mov al, 3; jmp` copies is merged.
- 72cae0: the late layout pass does nothing here (no pull, move or copy line). #2550's delay needs a real join
  statement, and a dead one leaves no block.
- 4e7990: by #2612, the original's `mov eax, imm32` is the return value's preferred copy into eax, so invalidTrack was
  still a variable at that point. If/else and `?:` forms of a separate result fold back to `mov ax` or add a select.

**Next.** 629920 needs a natural statement that keeps pPed's priority at 41 or below with currentCombo assigned
early. Per-block priority lines (helpers/idareg's hook) would show which block gives the +13.
