# CVector's Magnitude: the DWARF, Steam and cl 13 disagree on where the brackets go

Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.

Family: floats

**Symptom:** VC10 gives Steam's roadblocks code (4619c0) only with an unbracketed `CMaths::Sqrt(MagnitudeSqr())`
(2026-11-14-0815), where cl 13 needs the bracketed sum for 1.0's Magnitude callers. Which header is the original's?

**What the original's DWARF says** (libGTASA.so, `llvm-dwarfdump --debug-info` and `--debug-line`, every CU):
- CVector's class runs from Vector.h:18 to past 105. Its members are declared at 21-23 (constructors), 25 Normalise,
  26 NormaliseAndMag, 28 Magnitude, 29 Magnitude2D, 30 MagnitudeSqr, 31 Magnitude2DSqr, 38-42 the operators, 48
  FromAdd, 55 FromSubtract, 62 FromMultiply, 69 FromDivide, 77 FromCross, 84 FromUnitCross, 95-96, 98 Set, 105 Eq.
- Magnitude, Magnitude2D and Magnitude2DSqr are defined where they're declared, in the class. MagnitudeSqr's
  definition is at 176, after the class (all 135 of its out-of-line DIEs in Vector.h), with its sum on 178.
- Each of Magnitude's 568 inlined copies has MagnitudeSqr and Sqrt inlined in it, called from line 28. None has
  DotProduct. Line 28 has no rows of its own, so nothing shows whether `MagnitudeSqr()` is bracketed there.
- DotProduct is defined at line 33, inside the class, so it's a friend (all 73 of its abstract DIEs in Vector.h). Its rows are loads at
  columns 77, 84, 91, 98, 105, 112, multiplies at 79, 93, 107 and adds at 86, 100. r15c clang gives the same columns,
  12 to the left, for `\tfriend float DotProduct(const V& v1, const V& v2) { return (v1.x * v2.x + ...); }`.
  `CVector` is 6 characters longer than `V`, twice, so the line is
  `\tfriend float DotProduct(const CVector& v1, const CVector& v2) { return (v1.x * v2.x + v1.y * v2.y + v1.z * v2.z); }`.
- Line 178 has loads at 10, 16, 22, multiplies at 11, 17, 23 and adds at 14, 20, which is `x*x + y*y + z*z` with x at
  column 10. That fits `\treturn (x*x ...` or `\t\treturn x*x ...`. The file's whitespace isn't regular: line 31
  fits `\tfloat Magnitude2DSqr() const { return x*x + y*y; }` exactly, but line 29 is one column short of
  the same shape with a tab. So the columns can't decide the bracket.

**What each header gives:** measured with `try-func.py --all` on cc35b79db (main). VC10 is `dual.py --nonmatching --diff`
against Steam, counting `>` lines, so not normalised.

| Vector.h | cl 13 `--all` | VC10 4619c0 | VC10 451b70 |
|---|---|---|---|
| main: in-class `Sqrt((MagnitudeSqr()))`, sum unbracketed, free DotProduct | 0 failed | 1095 | 2 bytes off |
| A: `Sqrt(MagnitudeSqr())`, MagnitudeSqr after the class with `return (sum);`, friend DotProduct | 11 | 25 | 2 bytes off |
| A with DotProduct free after the class | the same 11 | | |
| A with the sum unbracketed | 41 | | |
| B: A's bodies, MagnitudeSqr in the class | 7 | | |
| C: `Sqrt((MagnitudeSqr()))`, MagnitudeSqr after the class unbracketed, friend DotProduct | 4 | 1095 | 2 bytes off |
| C with DotProduct free | the same 4 | | |
| D: C with `Sqrt(DotProduct(*this, *this))` | 23 | | |
| E: main with DotProduct a friend in the class | 0 | | |

- The out-of-class MagnitudeSqr adds exactly one symbol to everything declared after it. `il-dump.py` on
  ControllerConfig.cpp shows every number in the function's list 1 higher. That flips four functions: `GetControllerSettingTextKeyBoard`
  (52fe10, count-fragile per its comment), `CTaskSimpleFight::FightStrike` (6240b0, ebp/edi loads swapped) and the
  Stats and PedGroup pads (55a780, 5f8180). The first two have no pad.
- A bracketed `return (x * x + y * y + z * z);` gives every Magnitude caller the effect the bracketed argument does on
  cl 13: the 41 failures of A with the sum unbracketed, CreatePickupCoorsCloseToCoors, ApplyFriction and CEscalator::Update among them, are back.
  But it breaks seven matched functions that call MagnitudeSqr directly or are near a call. They differ by an
  operand-order or scheduling tie: `CPhysical::ApplySoftCollision` (54a2c0, a `push` moved past the sum of
  `CrossProduct(...).MagnitudeSqr()`), `LookForChatPartners` (66fda0), `CAutomobile::ProcessControl` (6b1880),
  `CBike::ProcessControl` (6b9250, `fld [edx+8]; fadd [esi+620h]` the other way round), `ProcessWheel` (6d6c00,
  ApplyTurnForce's argument copy), `ProcessBikeWheel` (6d73b0) and `UpdateTractorLink` (6e0050). ProcessWheel with
  Android's unbracketed `1.0f / (1.0f / m_fMass + ...)` is the same 10 bytes off. The DWARF's locals there are
  already ours.
- A friend DotProduct compiles the same as the free one and adds no symbols (E is 0 failed, the build matches, and
  rank-drafts.py gives the same numbers for every draft).
- `Sqrt(DotProduct(*this, *this))`, in the class with the friend, isn't the same as the bracketed argument on cl 13
  (D: 23 failed, mostly `__m28` task functions, so probably inlining). The 0815 note's "compiles the same" was for the
  out-of-class form after a free DotProduct.

**So:** 1.0's cl 13 accepts only the bracketed argument (C's body). VC10 and Steam accept only an unbracketed
argument, with the bracket in the return or nowhere. Bracketing both is A, which breaks seven cl 13 ties. As with
CMaths::Max (2026-11-14-0927), Steam's rebuild probably has a header of its own here. Vector.h keeps its in-class
Magnitude and MagnitudeSqr. DotProduct moves into the class as the DWARF's friend, which flips nothing.

**Try:** for a VC10 draft that differs from Steam by one `fstp/fld` pair before a Magnitude's sqrt, put that pair aside
(the 0815 note). Don't respell the header for it: cl 13's 1.0 bytes outvote it. If MagnitudeSqr ever moves after the
class, re-tune 52fe10, 6240b0 and the two pads for the one extra symbol.
