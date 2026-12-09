# 2026-11-18: fm-2754, CTaskComplexProstituteSolicit::ControlSubTask (6669d0): the quit chain without the nested pad test

**Done:** for #2754, replaced the quit path's nested `if (bPadQuitPressed) { if (...) ... else = 8000; }` with a flat
chain: `if (bPadQuitPressed && (iRand < RAND_MAX / 4 || m_iShagTimeLeft < 3000)) {...PROS_09...} else if
(bPadQuitPressed) = 8000; else if (m_iShagTimeLeft < 3000) {...} else {...PROS_01...; = 8000}`. It is Android's chain
with its last arm (`else if (!bPadQuitPressed) {...} else = 8000`) moved ahead of the 3000 test, and it matches. That
FAKEMATCH is gone. The turn force's per-arm subtraction keeps its tag, with a dated line listing the forms tried (taken
up from the attempt that stopped at a usage limit, which found the chain and tried the offsets).

**Learned:**
- The original's failed pad path goes straight to the 8000 store because that store is its own arm right after the
  PROS_09 arm, tested on the same `bPadQuitPressed`. cl 13 then threads the second pad test away (it tests the same
  operand), and 3000 no longer gets `ebp`, so iRand stays in `ebp`. Android's order (the pad's 8000 last) keeps the test.
- For the offsets, member selects, one or both differences as named floats, a CVector offset (initialised, if/else,
  `-=`) and a CVector or reference target all stay 26 to 97 masked. Only both named floats with the subtraction in each
  arm match, and the DWARF has no such locals.

**Next:** the offsets: a form where each difference has two definitions (stored before the call) without named locals.
