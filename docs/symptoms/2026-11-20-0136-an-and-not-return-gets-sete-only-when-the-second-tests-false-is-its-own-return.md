# `a && !b` returned as a bool gets `sete` only when b's `return false` is a return of its own

Family: flow

**Symptom:** the original ends `test bl, bl; je L; test al, al; sete al; ret; L: xor al, al; ret`, and every `&&`
spelling of `if (a && b == false) return true; return false;` gives `test al, al; jne; mov al, 1; ret` instead
(CEventGunShot and CEventAcquaintancePed::TakesPriorityOver, 4ac780 and 4af8f0, #3464).

**Try:** give b's false outcome a return statement that only b's test reaches. Measured on 13.00.9466 with a small test
(crD, t/tp1-3.cpp), with both bools computed before the test. The `&&`'s `!a` exit and the `return false` after a true
`b` are one block, so the select gets a second jump into its arm, and cl refuses it (the stage-1 rule of
[11-14-1104](2026-11-14-1104-two-stages-if-convert-a-constant-select-and-the-original-escaped-both.md)). These give the
`sete`:
- `if (a) return b ? false : true; return false;`;
- `if (a) { if (b) return false; return true; } return false;`;
- `return a ? (b ? false : true) : false;`;
- a second test of `a` after the `&&`: `if (a && b == false) return true; if (a) return false; return false;`, `else
  if (a) return false;` or `else if (a && b) return false;`. cl jump-threads the second `a`, already known true on
  that path, so `b`'s true outcome lands on that return.

These branch: `!b` or `b == false`, `return a && !b;`, `bool r = a && !b; return r;`, `(a && !b) ? true : false`,
`else if (a == false && b)`, `if (b) return false;` and `if (a == false) return false;`. `return !b;` inside `if (a)`
gives `xor ecx, ecx; sete cl; mov al, cl` (the int promotion is kept). In both functions above, the second-test forms
compile under r15c to libGTASA's code, DWARF and rows (the extra line has no row), where ours doesn't.
