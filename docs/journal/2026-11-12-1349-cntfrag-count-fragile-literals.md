# cntfrag: what the other count-fragile functions follow

Task: repeat #1980's mod-64 analysis for the pads outside Camera/PedGroup/train: Stats.cpp (#1259), Init_overlay.cpp
(#1600's pad) and EventHandler.cpp (#1157, and 4be7d0 of #1233); move the critical symbol to a natural place if that
centres it, else record the room.

- Wrote N-sweep and bisection helpers (`/home/owner/.cache/gtasa-pc/helpers/cntfrag/`, README there). `try-func.py
  <unit>` without an address compares the whole unit in one compile, 1-4 s per N.
- EventHandler: 4c2610 bad at +8..+16 only. Bisection put the boundary at the function itself, then inside it at the
  `new CTaskComplexPartnerShove("CompPotPedCollResp", ...)` line: the literal. Hoisting the literal to the top of the
  file confirmed it. No other home for a literal, but the pad wasn't centring anything: removing all 28 declarations
  gives 35 up / 19 down (was 7 / 47), and no other function of the unit moves. Removed it. 4be7d0 doesn't move at all.
- Init_overlay: ReadIniFile no longer reacts to the count; LoadHandlingData does, through `"DATA"` (first SetDir).
  21 up / 34 down already; without the pad it'd be 1 down, centring would give ~28/27. Left the pad, fixed its comment.
- Stats: FindCriminalRatingString no longer reacts; ConstructStatLine does, through several literals (ST_PR14, ST_MILE
  or "%.2f %s", and something earlier): 25 of 64 counts, scattered, 1 up / 0 down. Left the pad, fixed its comment.
- Not done: #1157's other workarounds (CHandShaker in Camera.cpp, UpdateSoundDistances in Camera.h) are in #1980's
  files; with the literal known they might be retried.
