# Two null tests merged after colouring, and the zero register comes with the triangle

Family: flow

**Symptom:** a select on `m` followed by an inline getter's test of the same `m` comes out as one test, and the
getter's null-arm zero is stored from `m`'s register (`mov [esp + 28h], eax`) instead of as an immediate. It looks as
if the IL threaded the second test into the first and the zero was then replaced by the known value. That isn't what happens.

**What it is** (cl 13 at the game's flags, 6513a0's water block alone with the game's headers; the logging cl's
`blocks` and `node` lines):
- The tests are merged by the jump optimiser after register allocation, not by the IL's `retarget known`. The log
  has `retarget thread jmp@<select>` (the select's `jne` goes past the getter's identical `test eax, eax`),
  `retarget flags` (on to the getter's non-null arm) and `pull <null arm> after jmp@<select>`. With an if/else
  select there's an `over` first, which hoists the non-null `lea` above the `jne`. Both shapes end in the same code
  but for the store.
- The store follows the select's IL shape:
  ```cpp
  CVector *p = &v->m_pMat->GetTranslate();       // triangle: eax, p's priority 13
  if (!v->m_pMat)
      p = &v->m_transform.GetTranslate();

  CVector *p;                                     // if/else: immediate, p's priority 9
  if (v->m_pMat) p = &v->m_pMat->GetTranslate(); else p = &v->m_transform.GetTranslate();
  ```
  Each shape gave the same result in about 80 spellings. Triangles: `== NULL`, `== false`, a bool or int for the test,
  an empty or `(void)0` then-arm, a dead store in the arm, `if (m) goto L`, an out-of-line goto, a one-case switch,
  `while`, `for` or `do` with `break`, a second (local) store in the arm. If/elses: either arm first, `?:`, a CMatrix *
  local, the pointer set again in the non-null arm (the first set is then dead) or copied there. The one triangle with
  the immediate stored to a global in its arm, which reloads `m_pMat`, and then the tests aren't merged.
- In small cases without a getter, the store sits in the then-arm of `if (!m)` (`if (!pp->m) { p = &pp->t; r.z = 0; }`):
  that gives `m`'s register there too. In an else arm (`if (pp->m) gi = 1; else { p = &pp->t; r.z = 0; }`) it's
  the immediate, even with the pointer set before the test.

**Try:** the zero's register and the triangle's priority can't be had apart by spelling the select. A `?:` of two
CVector temporaries with the null assignment in its null arm (`m ? CVector(m->GetRight()) : (p = alt,
m_transform.GetRight())`) does store the immediate. But it adds a temporary and a pointer select, so it's no use where the
original's getter keeps one return temporary.
