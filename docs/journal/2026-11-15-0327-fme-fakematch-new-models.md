# 2026-11-15: fmE, open C/D FAKEMATCH issues against the new exact models

**Done:** went through the open C/D cleanup issues (skipping claims or replies from others in the last 6 hours, count-only
and padding tags, #454 and 606ba0) looking for a tag one of the new models (scheduler #2528, tail merge #2539/#2550/#2551,
frame list #2554, KeepIt #2553, dead stores #2561, nested ifs and default stores #2560, header costs #2544/#2562) can
decide. Two tags go:
- #2505 `CWeapon::Fire` (742300): the grenade clamp as two one-line ifs. cl threads the stored 0.2 past the second test
  itself, so the bytes equal the else-if's; libGTASA's rows 381/382 are two lines of identical shape ([10 17] each),
  which two one-line ifs reproduce and a MAX doesn't (one column).
- #2149 `CCarCtrl::TestCollisionBetween2MovingRects` (425b30): `ReturnVal = 1.0f;` right ahead of the loop. The `fld 1.0`
  is in the block after the last GetPosition branch; the scheduler orders it inside that block, so any line from
  HisBBHalfLengthPos to the loop matches (swept), and libGTASA has no rows from the bounding boxes (3692) to the loop
  (3711), where the tag's line between them is ruled out.

**Learned:** symptom 2026-11-15-0327. Notes posted: #2269 (FireSniper: #2561 says the vanished bFiredByPlayer reader was
removed after regalloc - identical arms or `||`; libGTASA puts the scale alone at 2430 right after Normalise and leaves
2431-2440 code-less before AddBullet, so the reader sits there, not round the scale).

**Checked, no change:** #2113 (declaration order of found_pack/SaveSucessFull makes no difference, as #1929 says; Android's
test spellings don't help; the PC menu has no Android text for line-diff); #2238 (every single-call form keeps the
9-byte slot swap); #1067 (#2561 classifies the m_pPlayerData store as an escaped local's store followed by calls - the
EventGroup calls after the join - so it is pEntity's or a sibling block's escaped local, not a late-folded reader);
#1751's TaskBasic site (libGTASA has 7 code-less lines between BroadcastDeparture 4537 and the return 4545, room for the
store, not proof).
