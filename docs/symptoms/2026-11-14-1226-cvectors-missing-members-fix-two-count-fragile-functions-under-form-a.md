# CVector's missing members: the original's list fixes two count-fragile functions under form A

Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.

Family: classes

**Symptom:** with Vector.h in form A (2026-11-14-1129: MagnitudeSqr declared in the class, defined after it with
`return (x * x + y * y + z * z);`), `GetControllerSettingTextKeyBoard` (52fe10) and `CTaskSimpleFight::FightStrike`
(6240b0) differ in their registers, and both match with one more symbol ahead of them.

**The original's CVector** (llvm-dwarfdump of libGTASA.so's `CVector` DIE, every member with its declaration line):
constructors 21-23, Normalise 25, NormaliseAndMag 26, Magnitude 28, Magnitude2D 29, MagnitudeSqr 30, Magnitude2DSqr 31
(DotProduct, a friend, 33), `operator+=` 38, `operator-=` 39, `operator*=(const CVector &)` 40, `operator*=(float)` 41,
`operator/=` 42, FromAdd 48, FromSubtract 55, `FromMultiply(const CVector &, float)` 62, FromDivide 69, FromCross 77,
FromUnitCross 84, `FromMultiply(const CMatrix &, const CVector &)` 95, FromMultiply3X3 96, Set 98, Eq 105. Ours lacked
`operator*=(const CVector &)`, FromDivide, FromUnitCross and Eq, and declared FromMultiply(matrix) and FromMultiply3X3
right after Normalise. None of the four has an out-of-line copy (`nm`) or an inlined one, so no body is known; Android
declares them without one.

The compound operators' inlined copies have their parameters at 129 (`+=`), 138 (`-=`), 147 (`*=(float)`) and 165
(`/=`, its `oof` at 167), after the free operators (112-122, one line each) and before MagnitudeSqr (176): they're
declared in the class and defined after it. Nothing is inlined from 156, a 9-line gap like the others'.

**Measured** (`try-func.py --all`, form A with solo49's five natural edits, 7 failed before):

| Vector.h | failed |
|---|---|
| A + the order only (FromMultiply/3X3 moved to 95-96) | the same 7 |
| A + the four declarations, no reorder | 10: 52fe10 and 6240b0 stay or move, and 4e6f60, 518500, 51a740, 4c2610 (#1157's pad) flip |
| A + both | 10: 6240b0 matches; 52fe10 and the four above don't |
| A + both, compound operators defined after the class, `*=(const CVector &)` declared only | 7: 52fe10 and 6240b0 match; 4e6f60 and 51b120 (#1980's pad) flip |
| A + both, the four with guessed inline bodies in the class | 7: 52fe10 and 6240b0 match; 4e6f60 and 51a740 flip |
| A + both, compound operators after the class, `*=(const CVector &)` defined there too (`x *= v.x; ...`) | **6**: 51b120, 55a780, 5f8180 (the pads) and 66fda0, 6b1880, 6b9250 |
| the same with the free operators moved ahead of the member definitions (as at 112-122) | the same 6 |
| the same plus `operator*(const CVector &, const CVector &)` (117, removing Physical.cpp's and Floater.cpp's copies) | 9: 518500, 51a740, 52fe10 and 5bd830 flip |
| main's Magnitude/MagnitudeSqr with the original's members and operator layout (this PR) | **3**: the pads 51b120 (113 bytes), 55a780 (3), 5f8180 (9) |

So the members the original declares are the symbols 52fe10 and 6240b0 were missing under A. 52fe10 alternates with
every added symbol (as solo49's sweep showed: odd N match), so it's the whole list that fits, not any one of them.

**What still resists under A**, with the members:
- `CAutomobile::ProcessControl` (6b1880): pHandling's address temporary is tv3122 (rank 815e, above m_fBrakePedal's
  098e); main gives tv3120. One float bracket in the static-frames test's `CMaths::Sqr(...)` argument moves it to 3123,
  two to 3124 (0 mod 4, which matches), so the test is in its window. No change: `nCarFlags |= 0x10`, a bare
  `m_nNumPassengers` or `m_nBusDoorTimer` test, bSkipPhysics declared at the top (the DWARF's line 4966),
  Android's braced limits, `GetBrakePedal()`, `CTimer::ms_fTimeStep` for GetTimeStep, the test's comparison turned round,
  brackets round CVector expressions, constants or calls. DotProduct for MagnitudeSqr is +8, Magnitude +5.
- `CBike::ProcessControl` (6b9250): `fSpeedMag = m_vecMoveSpeed.Magnitude()` (line 1744) squares tv6819, tv6823, tv6827
  (x, y, z) and sums y, x, z. Main with #2345's bracket has 6817/6821/6825, which match, and main without the bracket
  6816/6820/6824. So under A the original has two fewer of these nodes than our text, as in 6b1880: in both functions
  the original's count is what our text gives with the static-frames test's two MagnitudeSqr() as main's (no paren).
  tvwhy's model gives no uniform shift that sums x, y, z from A's numbers (-8..-1: z first; +1..+3: y, x, z; +4..+7:
  x, z, y).
- `LookForChatPartners` (66fda0): unchanged (440 bytes, the GetTaskType() calls' order).

**Try:** for 6b1880 and 6b9250, a form of the static-frames test with the DWARF's inlines (MagnitudeSqr and
CMaths::Sqr on each of its two lines, GetTimeStep only on the first) and one node fewer per comparison than
`v.MagnitudeSqr() <= CMaths::Sqr(limit * CTimer::GetTimeStep())`. The original's rows put the first line's multiply
3 characters further right than ours (col 79, after `\t\tif ((` at 7), so something is written there that ours lacks.
