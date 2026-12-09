# 2026-11-12: drafts 70-400 bytes off; ClearThisPrint and ClearThisBigPrint match (md1)

**Done:** measured every `nonmatching` row (323, Camera.cpp left out) with `try-func.py SOURCE ADDR --symbol S --flags
/DNONMATCHING` and took the first function's byte count. Of the game drafts in the 70-400 band, most comments already
record several sweeps (gp3a-d, nslot, swp, na*, p2f); the two messages.cpp drafts had almost none.

- `CMessages::ClearThisPrint` (69ea30, 296 bytes off) and `CMessages::ClearThisBigPrint` (69ebe0, 330) match: the else
  arm shifts the entries with `CopyIndex = Index;` and its own counter. The original's `mov edx, edi` before the shift
  loop was that copy; with one variable cl couldn't give it edi across the `rep movsd` and spilled something else
  (symptom 2026-11-12-2140). ClearThisBigPrint also resets its flags in ClearThisPrint's order and clears Index before
  `RowIndex++`, the order the original's `xor edi, edi; inc edx` has.
- `CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0): the HateBadlyLit constructor scores the same with its members
  in the initialiser list or the `-1` test on the parameter. Noted in its comment.
- `CTheScripts::AddToListOfConnectedLodObjects` (470980): GetIndex read inside the loop (for cl to hoist) is further off.
  Noted in its comment.
- `CPed::PositionPedOutOfCollision` (5e0820) and `CPlayerPed::FindWeaponLockOnTarget` (60dc50): looked at, nothing new
  tried that changed them.

**Learned:** a register-to-register copy of a counter just before a loop can be a second variable in the source. Where
the two loops share one variable, cl can't fit it round the `rep movsd`.

**Next:** of the other loops in src/ that shift an array down by one (`a[i] = a[i + 1]`), only
`CWorldScan::ScanWorld`'s is in a draft; it's worth checking for the same copy. AddAcquaintanceEvent's constructor cost
and PositionPedOutOfCollision's out-of-line operator- are still inliner questions the logging compiler hasn't answered.
