# 2026-11-16: t45f: PlayBackThisFrameInterpolation's loop head

**Done.** `CReplay::PlayBackThisFrameInterpolation` (45f380) is still a draft, 65 -> 21 masked (rank-drafts), 2669 ->
46 bytes. Two source changes:

- the loop head is `while (pAddress == pAddress && (pPacket = ...)[0] != 8)`: the self-comparison is rotated and then
  folded away, so the 8 test is the one top test, as in the original (symptom 2026-11-16-0327). A dead bool flag gives
  the same head but grows the frame; `for (;;)`, `do { } while (true)` and a goto loop are all rotated (rot.py `S`).
- the camera's RwMatrix stores go through `RwFrameGetMatrix(pFrame)` each time, which folds the `+10h`.

**Left (in the draft's comment):** two rank equations (the GetSlot flag tests' `add tv $T` order in four cases, the
`unk * (1 - Interpolation)` products), the first inlined ScaleAll's pointer bias, and the head's and case 1's register
choices. Rank arithmetic says the GetSlot order needs tv1461 at exactly 1565 (mod 1024); no pad was tried, since the
other gaps would still be open.

Helpers: .wt/t45f/build/rt/ (var.py runs variants through rot.py's logging C2 and rank-drafts; lc.sh; rk.sh).
