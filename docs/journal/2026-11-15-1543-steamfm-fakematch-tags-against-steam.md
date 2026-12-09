# 2026-11-15: FAKEMATCH tags on invented or unrecoverable text, tested against the Steam re-release (steamfm)

**Tried:** for each tag, the function's Steam copy (found by searching the Steam exe for VC10's bytes with relocations
masked; none of these functions has a `config/steam.csv` row), then the tagged form and the natural alternatives
compiled with VC10 and compared with it (`dual.py --diff` with a temporary row, not committed), and cl 13 on each.
Masked-instruction counts are VC10 against Steam.

- #2504: `SpecialEntityCalcCollisionSteps` (5e3e90 / 5ffbd0, exact): tagged 71, Android's text 0. Android's text with
  the third quotient's parentheses dropped matches cl 13 and Steam: tag removed (symptom 2026-11-15-1544).
  `ApplySpringCollision` (543c90 / 554ba0) and `Alt` (543d60 / 554c70): Android's product 0, tagged 6 and 8; any
  redundant parentheses round Android's tree also 0, while every reordered tree that cl 13 matches is 5 off. Steam backs
  Android's text; no form found for both compilers, tags kept. Radar `SetupRadarRect` (584a80 / 5a1d60) and
  `GetTextureCorners` (584d90 / 5a2040): tagged 0, Android's `11 - y` and `- 3000` 19 and 41.
- #2625: `CanIKReachThisTarget` (609f80 / 626bd0) and `DoesPlayerWantNewWeapon` (609710 / 6262a0), exact: tagged 0,
  Android's `m_nFlags &` 14 and 33; jet pack `ProcessControlInput` (67e7b0 / 6aa5a0): Steam has the bool's
  `mov; shr; test al, 1` at the site, which only the tagged form gives.
- #2637: `IsEnvirinmentMappingSupprted` (5d8980 / 5f4530, exact): tagged 0; nine natural last lines all 1 (VC10 folds
  the `movzx` as cl 13 does).
- #2647: `ProcessCurrentString` (71a220 / 737b90): tagged 14; Android's single loop test 15 (VC10 aligns the loop head
  with a `lea ecx, [ecx]`, Steam doesn't); before #2632's store placement 87; reverting each placement 19-49, but for
  LastWordEndx/FirstWord's order (14, neutral).
- Steam can't tell: #2631 (563950 / 57cb60: both forms give Steam's 47 bytes), #2598 (4e6550 / 4f1760: the `||` and
  the two ifs give the same VC10 code), #2611 (70fae0 / 7588e0: VC10's frame is 0x120 with `vec[4]` and `vec[2]`,
  Steam's 0x11c, 231 off anyway), #2547 (Steam links the same RW objects).
- Skipped: #2610 (a claim/reply under 6 hours old).

Helpers in the worktree's build/steamfm/ (copied to helpers/steamfm/): find.py (VC10's function searched for in the Steam
exe, or compared at an address), vr2.py (named text variants through dual.py --diff and seq2.py), the variant files.
