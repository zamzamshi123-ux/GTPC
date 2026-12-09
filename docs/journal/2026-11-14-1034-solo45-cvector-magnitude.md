# 2026-11-14: CVector's Magnitude in the original's form (solo45)

**Done**
- Read Vector.h's inlines out of libGTASA.so's DWARF: the class's member lines, where each inline is defined, which
  inlines each one calls, and every Vector.h row's line and column across the whole line table. Magnitude is in the
  class (line 28) and calls MagnitudeSqr and Sqrt. MagnitudeSqr is declared at 30 and defined after the class at 176.
  DotProduct is a friend defined in the class at 33, on one line with its sum bracketed (checked with r15c clang).
- Measured eight headers with `try-func.py --all` and VC10 (table in docs/symptoms/2026-11-14-1034-*). The DWARF's
  layout with an unbracketed `Sqrt(MagnitudeSqr())` and a bracketed return, the only form both VC10 and cl 13 accept
  for Magnitude's callers, takes 4619c0's VC10 side from 1095 differing lines to 25. But it breaks 7 matched functions
  on cl 13, as ties. The out-of-class MagnitudeSqr also adds one symbol, which flips 52fe10 and 6240b0 (no pads) and
  the Stats and PedGroup pads.
- Vector.h keeps Magnitude's and MagnitudeSqr's in-class bodies and gets DotProduct as the DWARF's in-class friend,
  which flips nothing. Comments in Vector.h say what the DWARF has and why the rest stays.

**Learned**
- cl 13 and VC10 disagree on the bracket in this header: cl 13's 1.0 bytes need the bracketed argument in Magnitude
  and no bracket in MagnitudeSqr's return, and VC10's Steam bytes need no bracketed argument. Like CMaths::Max, Steam's
  rebuild probably has a header of its own. The DWARF can't settle it, because line 28 has no rows and line 178's
  column fits a bracket or a second indent.
- A friend function defined in the class compiles the same as a free inline after it, and adds no symbol.
- `Sqrt(DotProduct(*this, *this))` in the class isn't the same as the bracketed argument on cl 13 (23 failed).

**Decided:** no 451b70 or dual-patch change. Its VC10 side is still the 2-byte x/y load order, which is CMaths::Max's
(0927), with every header tried. No pads flip.

**Next:** if the maintainer wants the DWARF's out-of-class MagnitudeSqr anyway, it needs 52fe10 and 6240b0 re-tuned
for one more symbol, as well as the two pads. Moving it alone, unbracketed, breaks nothing else (C in the table).
