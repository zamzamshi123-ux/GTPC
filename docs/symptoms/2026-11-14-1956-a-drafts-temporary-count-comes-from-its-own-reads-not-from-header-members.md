# A draft's temporary count comes from what it reads, not from header members ahead of it

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Corrected** (2026-11-15-0845-*): the `/FI` measurement below came from sweeps that wrote other declaration kinds to
the same `/FI` paths, which the compile cache before #2572 answered with the first kind's object. Measured fresh on
ab0136e52 (`/DNONMATCHING`, `/FI` of 0-5, 8, 16 and 32 declarations of five kinds): 723750's code is the same in all 46
compiles, but 430050's is not. Its #2511 body (carctrl.cpp at bb0cf1269, today's headers) has a second form at shifts 2,
3 and 20-22, and the body that matches since #2544 fails at shifts 18-19 and 36-38 without `/DNONMATCHING`.
So 430050 is count-fragile, and "nothing moves" holds for 723750 only. The **Try** (compare Android's text with the
draft's getters before counting symbols) still holds.

**Symptom:** a draft is "one or three symbols short": an initialised dummy local at its top (`float x = 1.0f;`)
fixes some commutative orders (C2 temporaries' ranks, 2026-11-14-1747), and header members the DWARF declares look
like the natural source. In `CCarCtrl::GenerateOneRandomCar` (430050) and `CBulletTraces::AddTrace` (723750) they
can't be: through `try-func.py ... --flags '/DNONMATCHING /FIZ:<file>'`, 0 to 5 file-scope declarations ahead of the
unit (externs, statics, structs with members and static data members, inline functions with an `if`; up to 32 for
723750) leave the function's code byte for byte as it is. The C2 temporaries and the camera rows' memory-operand
numbers are per function, so only the function's own trees move them.

**Try:** measure with a `/FI` sweep before adding header members for a draft. If nothing moves, look in the
function for a read the original makes another way. In 430050 it was `TestColPoint.m_vecPosition.z` where the draft
called `TestColPoint.GetPosition().z` (three times): Android's text reads the member. With the member read
(ColPoint.h makes `m_vecPosition` public, as #2520 does; a `friend class CCarCtrl;` adds a name to every unit and
flips CShopping::LoadStats) the Density loads and both `FindNodePointer(FromNode)` sums are the original's, the same
as near4's probe: 9 masked to 1 instruction. Compare Android's text with the draft's getters before counting
symbols. The DWARF's inlined-call list doesn't settle it: a getter that only returns a member reference compiles to
nothing and is never listed (#2520), so a missing entry proves nothing. File-scope members still matter for
the count-fragile functions whose windows are front-end symbol numbers (string literals, globals; 2026-11-12-1349).
