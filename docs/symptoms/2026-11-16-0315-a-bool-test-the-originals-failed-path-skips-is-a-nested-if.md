# A bool test the original's failed path skips is a nested if

Family: flow

**Symptom:** an else-if chain on Android's text, `if (b && (x || y < k)) {A} else if (y < k) {B} else if (!b) {C;
s = v} else s = v;`, where the original's path through `b` true and the inner tests false goes straight to `s = v`,
and `C` has no `test bl, bl` ahead of it. Ours keeps that test, laid out as a block both paths reach. A constant used
along the chain (3000 here) can also take the callee-saved register the original gives a variable (iRand's `ebp`),
which then gets spilled after its call.

**Try:** the test of `b` nested, `if (b) { if (x || y < k) {A} else s = v; } else if (y < k) {B} else {C; s = v}`.
cl 13 threads a test only from a block that tests the same operands (docs/symptoms/2026-11-15-2040-*), so no form that
reaches a second test of `b` from the failed `y < k` compare can lose it. In 6669d0 this took 64 masked instructions to
50 and gave iRand `ebp` back. libGTASA's columns on the line fit Android's single condition, so it's tagged
(FAKEMATCH #2754).
