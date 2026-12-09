# A flag that starts true and is cleared moves the set path's body past the epilogue

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a bool local set under some tests and tested once afterwards, `bool b = false; if (cond) { if (x) b =
true; } else if (y) { A } if (b == true && z) { B } else if (c) { C } else { D }`, and the original lays `C` and the
function's tail out straight after the tests, with `A` and `B` after the epilogue, each jumping back: the path where
the flag stays false falls through, and the tests' jumps to `B` are far ones. Ours has the blocks in source order (`B`,
`A`, `C`, the tail, the epilogue, `D`), the same instructions otherwise. `CTaskSimpleUseGun::ProcessPed` (62a380),
`bPositionBlocked`: 94 lines of diff, 0x41 bytes shorter than the original (its jumps are near).

**Try:** write the flag so that it's true on the path the tests are on and cleared by the exception: `bool b = cond;
if (b) { if (!x) b = false; } else if (y) { A }`. The function matched at once. Every form tried where the flag starts
true and is cleared gives the original's layout (`bool b = true;` with `b = false` in the inner if and in the else,
before or after `A`; the outer `if` on the negated condition), and every form where it starts false and is set gives
source order (Android's, `if (!x) ; else b = true;`, the flag assigned in both arms of the inner if, `b = (x);` inside
the arm). The optimiser threads each test's jump past the flag's test to the outcome (`retarget known`), and which
outcome's block stays in line follows the flag's value on the fall-through path, not the order of the source's arms. So
for a flag's two outcomes laid out the other way round, turn the flag's default round before reordering the code it
guards (FAKEMATCH #2145, as only the layout says which the original wrote).
