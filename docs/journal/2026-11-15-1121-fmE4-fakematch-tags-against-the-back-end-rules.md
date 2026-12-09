# 2026-11-15: FAKEMATCH tags read against the back-end rules (fmE4)

**Done.** I took open cleanup issues whose workaround is about register choice, saves, spill stores, block order, slots or
macros, and that no running agent held or anyone had touched in the last 6 hours. I read each against tonight's rules
(#2597/f2598 shrink-wrapping, #2602 pull, #2603 frame, #2607 store placement, #2612 scratch picker, #2613 macros).
- #2239 closed: `CCam::Process_Cam_TwoPlayer_InCarAndShooting` (519810). Android's `float RotateCam = 0.0f;` stores the
  zero in the entry block (519840). The original stores it at 519be7, in the block of the first X clamp test. By #2607,
  cl 13 keeps a local's store in the block of its assignment, so the assignment was there. The DWARF declares the
  variable at the top (8074) and shows no initialiser, which is the tagged text. The comment is now a plain note.
- #2163 closed: `CPed::ProcessEntityCollision` (5e2530). libGTASA's 3865 has columns [7 71 86 90]. Android's text gives
  [17 67 82 86] (-10, +4, +4, +4), so it is 14 characters short before the `>`. With `(fHitGround = ...)` and the `&&`
  group unbracketed inside the `||`, ours gives [17 81 96 100], -10 throughout, and still matches. The DWARF's 3877
  subtracts the value 3865 compared. By #2603 rule 1, only one variable holding both values gets the slot.
- #2387: `CMenuManager::DrawContollerScreenExtraText`'s (57d8d0) ComboColour is a named colour. It now uses the DWARF's
  ErrText for the text, and its tag is gone (symptom of the same time). The issue stays open for 4a2c40 and 5f5d80.
- #2515: `CPedAcquaintanceScanner::IsScanPermitted`'s (603a30) head is now libGTASA's nested tests (2100, 2103), with the
  declaration at the top (2094) and `bIsPermitted = true;` in each arm. A `= true` ahead of the IsAlive return moves
  ebx's save to the entry (#2597): 161 bytes, which is Android's text. After the return but ahead of the tests it leaves
  `mov bl, 1` ahead of the jne (139). line-diff has no hunk of ours left in the head. The tail keeps its tag (below).

**Learned.**
- 603a30's tail: PC returns bIsPermitted's bl when a friend is found, which `return Find()` can't give (47 bytes), so
  mobile's tail (2142, 2147, 2152) isn't PC's. The first test has to share its `return false` with the second. As an if
  of its own, the merged return block is laid out right after it (three ifs, or `if (A)` then `if (!B || !C)`: 34
  bytes). `A || B || C` and `if (A || B) return false; if (!C) return false;` both match.
- 587000 (#2331): bare, the runway copy is `mov edx, [ecx+8]; mov [esp+14h], edx`, a round-robin pick (#2612). The
  original has `fld; fstp` (no pick), and the next pick after the CRGBA call is edx in the original and eax in ours,
  exactly one turn. So the copy has to be an x87 copy. Which spellings give one is a code-generator question that
  none of these rules answers.
- 602c00 (#1067): `[esp+30h]` is written twice, by `= NULL` and by the m_pPlayerData copy, and never reloaded. That's
  #2561's kept store to an escaped local, not a spill (#2607 covers spilled ranges only).
- 4c9680 (#2238): #2603 rule 2 is the tag's own mechanism. The store written in both arms counts twice before
  cross-jumping merges the calls. libGTASA's rows (one test at 831, one call at 835:19, nothing at 832-834) leave no
  room for a second arm.

**Next.** #2331 needs a float copy that cl 13 compiles to x87 instructions. #2238 needs a counted reference to
pParentFrame that leaves no row. #2515's tail needs PC's own text (it isn't mobile's).
