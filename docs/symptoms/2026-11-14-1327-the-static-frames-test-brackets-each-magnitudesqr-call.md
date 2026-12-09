# The static-frames test brackets each MagnitudeSqr() call: the columns and CAutomobile::ProcessControl agree

Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.

Family: floats

**Symptom:** under CVector's form A (2026-11-14-1129, 1226: MagnitudeSqr defined after the class with
`return (x * x + y * y + z * z);`, Magnitude `CMaths::Sqrt(MagnitudeSqr())`), `CAutomobile::ProcessControl` (6b1880),
`CBike::ProcessControl` (6b9250) and `LookForChatPartners` (66fda0) differ with Android's text.

**What the original's rows say** (`../gtasa-android/tools/lines.py ... --cols` on libGTASA.so, against r15c clang's
rows for candidate texts in a stub file, 2 tabs of indent):
- The static-frames test is written with each `&&` and the `||` at the start of a continuation line: Automobile.cpp
  5142 `[7 79]`, 5143 `[3 76]`, 5144 `[3]`, 5145 `[3 41 62]`, 5146 `[3 36 96]`, 5147 `[3]`. r15c gives exactly that
  pattern (the compares at col 3, each `&&`'s column) for `\t\tif ((a <= ...)\n\t\t&& b <= ...\n\t\t&& ...\n\t\t|| bForceStatic)`.
- Android's text in that layout gives the multiplies at 76 and 74. `(m_vecAverageMoveSpeed.MagnitudeSqr()) <= CMaths::Sqr(...)`
  on both lines gives 78 and 76. Bike.cpp's test has `[7 78]` and `[4 77]` (its `&&` at col 4), which is that
  bracket on both lines exactly. Automobile's first line has one more character still (79), not found.
- Line 5145 (and 5122, `GetDamageImpulseMagnitude() > 0.0f && GetDamageEntity() && ...`) has both `&&` 2 columns left
  of `> 0.0f`'s, so that comparison is 2 characters shorter in the original (Bike's `> 0.0` fits its own row).

**What cl 13 does with it** (`try-func.py` under A with solo49's edits; L is `(v.MagnitudeSqr()) <=`, S is
`CMaths::Sqr((f * t))`, P `CMaths::Sqr((f) * t)`, B brackets round the whole comparison):
- L and S are one C2 node each, P and B none. 6b1880 matches with any two (L L, L S, S L, S S, or LS on the first
  line alone), and differs by 18 bytes at +e1a with 0, 1 or 4. So the L L the columns show is a match there.
- 6b9250 never matches: 0 nodes leave 6 bytes at +350e (line 1744's squares), 1 or 2 nodes the
  `m_vecAveGroundNormal +=` z term at +1561 (31 or 18 bytes), 3 or 4 +2ca7. With L L it differs at +1561, +32f5 and
  +350e. The +1561 order is `[tv5723]` (this->z's address, an early temporary, 3 mod 4) against `[tv9217]` (the
  wheel loop's pointer, 1 mod 4); with no nodes they're 5721 and 9215 and it's the original's. FAKEMATCH #2345's
  unused locals at 0-16 don't match under L L (7: 27 bytes, 8: 18, 12: 25, the rest worse). Probes of 1-3 brackets at
  line 914's MagnitudeSqr() or 1610's fix +1561 and leave +2ca7. The DWARF's `bSkipPhysics` at the top (line 1678) is
  1159+ bytes off, and its `float fSpeedMag` in the wheelie arm (3326, also Android's) 830+.
- 66fda0 matches with one more node in either of its two comparisons (L, `(ms_fChatRange * ms_fChatRange)` or
  `CMaths::Sqr(ms_fChatRange)` on the vDiff line; L or CMaths::Sqr on the vehicle line). A bracket round the vehicle
  line's `0.2f * 0.2f` alone doesn't count. But the rows rule out L on both lines: the vDiff line's `<` is at 4533:27,
  which is r15c's column for `\t\t\t\t\tvDiff.MagnitudeSqr() <` (a constant right side puts the compare at the `<`),
  and the vehicle line's compare is at its `||`, 57, two columns left of Android's `0.2f * 0.2f) ||` (59): fits
  `0.2f*0.2f`, which compiles as Android's. Nothing on the vDiff line's right side has a row, so the node can't be
  placed from the DWARF.
- With all of these (A, solo49's five edits, L L in 6b1880, `(ms_fChatRange * ms_fChatRange)` in 66fda0),
  `try-func.py --all` gives `2 failed`: 6b9250 (18 bytes at +1561) and the PedGroup pad 5f8180 (9 bytes).
  The pads 51b120 and 55a780 match.

**Try:** under A, write 6b1880's test as the columns show it, `(m_vecAverageMoveSpeed.MagnitudeSqr()) <= ...` and
`(m_vecAverageTurnSpeed.MagnitudeSqr()) <= ...`, and Bike's the same way, as its own columns show it. Then 6b9250 still
needs 1 or 2 more nodes (mod 4) between the test and line 1158, as the 914 probes show, and something else for
+2ca7 and +350e, so look for the statements its eight unused locals stand in for. 66fda0 needs one node the rows can't place.
