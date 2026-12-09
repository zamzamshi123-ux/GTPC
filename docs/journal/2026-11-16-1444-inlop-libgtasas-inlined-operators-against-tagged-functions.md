# 2026-11-16: inlop, libGTASA's inlined operators against the tagged functions

**Done:** listed libGTASA's direct inlined operator entries (CVector, CVector2D, CMatrix and the compound operators)
in the 159 tagged game functions and drafts that have DWARF (87 have operators; Camera.cpp and the script-command files
skipped), matched each call line to the DWARF locals' declaration lines, and placed the rest in Android's text and ours.

- `FxEmitterBP_c::Render` (4a2c40): vecPrevOffset's product is libGTASA's `CVector(m_vel) * step` (732), exact. #2387's
  vecPos stays (81 bytes off without it, either product order).
- `CTaskSimpleJetPack::ProcessControlInput` (67e7b0): libGTASA's `vecDelta /= Max(...)` (3843), exact. #2625's flag
  test is still 1376 bytes off.
- `CBike::ProcessControl` (6b9250): libGTASA declares vecTempSpeed and inlines its `operator-` on one line (2894), where
  ours split it without a tag. One line isn't exact with any count of #2345's ints (best 8 bytes, an operand order), so
  the split is now tagged under #2443 beside vecOrigMoveSpeed's.
- `CPed::KillPedWithCar` (5f0360): libGTASA's overloads at 746 and 552 lose: the first is an out-of-line call here whose
  target shows this binary's `vecTrainMove * dot`, the second is 30 bytes off. #2518's pad stays.

**Learned:**

- Most DECL-line hits were the original's form already, Android-only code or a different algorithm; the one untagged
  invention (vecTempSpeed's split) was a count, like the tagged one beside it.
- An operator called out of line shows the overload in the call target, which outranks libGTASA's inlined entry.
- Table: `/home/owner/.cache/gtasa-pc/nearmiss/inlop.txt`. Kit: `/home/owner/.cache/gtasa-pc/helpers/inlop/`.
