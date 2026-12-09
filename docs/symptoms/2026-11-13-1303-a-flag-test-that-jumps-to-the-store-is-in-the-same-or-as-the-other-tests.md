# A flag's test that jumps to the store, not past it, is in the same `||` as the other tests

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** a draft is two bytes off in a function of several `if (!flag) { if (a || b || c) flag = true; }` blocks:
the original's `test bl, bl / jne` goes to the `mov bl, 1` that the three tests share, and ours two bytes further, past
it. `CEntity::IsEntityOccluded` (71fae0), at 71fcec and 71fdae (the second and third bounding-box corners).

**Try:** `if (flag || a || b || c) flag = true;`. Nested, the outer test skips the block; in one `||` it's one more
way into the store, which is what the original has (setting a flag that's already set). Where the next statement is
`if (!flag)` again, both forms thread the jump to the same place and give the same bytes (the fourth and sixth corners
there), so only the tests followed by something else show which was written. The same function's registers needed the
first corner's `if (a || b || c) flag = true;` as three arms that each set the flag (FAKEMATCH #2244, the mechanism of
2026-11-13-1204): the flag's priority goes from 48 to 64 and past a pointer's 50, and the three `mov bl, 1` merge. The
count is decided by the bytes there (two arms leave it), the place isn't: the fifth corner's test in three arms, or
the second's flat test in four, match as well.
