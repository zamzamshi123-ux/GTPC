# 2026-11-13: #2019 merged with main and re-measured (up2019)

- Merged origin/main (97 commits: /J, the header audit, #2088's CHandShaker move, #1855's TimeS match of
  Process_Cam_TwoPlayer_Separate_Cars). Camera.cpp's only conflict was that function's comment; main's form kept.
- Under the bracketed Magnitude the build was 52 bytes off: 37 in 513510 (Separate_Cars) and 15 in 717970
  (CEscalator::AddThisOne). build.py's file offsets are VA - 0x400c00 (0x112c87 is 513887, not 512c87). Both match
  with their lone-call brackets removed, i.e. Android's text: FAKEMATCH #1989 closes and #1855's DistApart bracket goes.
- #2081 (DoSunGlare, PossiblyFireHSMissile) closes: both use `.Magnitude()` again.
- CWeapon::DoTankDoomAiming (73d1e0) matches unchanged (10 bytes off with main's Vector.h).
- Swept the 60 game drafts that call Magnitude (build/magsweep.sh, try-func --flags /DNONMATCHING): no other new match;
  the 12 closest are unchanged against main's Vector.h except CCover::Update (6 -> 13 bytes).
- Still needing their brackets after the merge: DoDoomAiming (20 bytes without), SetupSuspensionLines (4), both #2011;
  ImproveNearClip's one bracket (#1855, 26 without).
