# 2026-11-14: swaps, the commute-swap hits of tvscan's scan

## Done

- **CPlayerPed::ProcessAnimGroups (6098f0) matches** (FAKEMATCH #2356): the default motion group's call result kept
  out of the sum's block by a repeated, always-true `if (bMotionHasFatAnims)`, and its local used at the top so it is
  numbered below nGroupChoice (symptom of this time). The major-rank analysis was right that no count could turn it
  while the call was forwarded; the fix was to stop the forwarding.
- **CPlane::PreRender (6c94a0) draft 1073 -> 8 bytes**: Android's argument order for the right line's DotProduct numbers
  its argument temporaries like the forward line's, so 10 (or 18) unused ints turn both x terms and keep the blends.
  Left: the hydraulics test's load order (a scheduler tie no source form tried moves).
- Notes only: IsApproachable (5ea220; with DotProduct for fDot and fDist the products are right and the sum misses by
  9 symbol numbers), CRope::Update (557530; Diff's z would have to be numbered before x) and GetIsLineOfSightClear
  (5f5a30; pointer reads rank in steps of 4000h, which no tv shift turns into the original's x, y, z sums).

## Learned

- A single-use local holding a call's result is forwarded into the expression; to see the local itself in the commute
  log, test for the forwarding first (a known-true `if` around the use is a cheap diagnostic). Labels, braces,
  `do { } while (0)` and `if (1)` don't stop it.
- The lea's base is the first sorted operand, except when the destination is one of the operands: then it is the base.
- In MAX/MIN-expanded DotProducts, the argument order decides how each pair of argument temporaries is numbered; swapping
  one line's order to Android's can line two lines' pairs up so that one count fixes both.
