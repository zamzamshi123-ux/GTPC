# An arm laid out ahead of its own test, jumped back to, is the first of two copies in the source

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a fallback arm (`or esi, 100h / mov [edi+14h], ebp / jmp`) sits before the test that leads to it, which
reaches it with a `je` backwards, and each of the two arms after that test stores the same value itself; ours has
the fallback after the other arm and the store once, hoisted above the `je`. `sub_4cc5c0` (4cc5c0), in two places.

**Try:** the choice is written twice in the source and cl merges the copies. For `if (depth > 16 && Check(8888)) ...
else if (Check(4444)) ... else 1555`, the original's layout came from the 4444/1555 choice under both outcomes of the
depth test (`if (depth > 16) { if (Check(8888)) {...} else { 4444 or 1555; depth = 16; } } else { 4444 or 1555;
depth = 16; }`), with the depth stored once after each inner `if`/`else` rather than in its arms: cl keeps the first
copy of the fallback and the second copy of the test, and copies the store into both arms. With the store in each arm
cl hoists it above the test whatever the statements' order. The simpler case next to it: `if (depth == 16 ||
!Check(X8R8G8B8)) 565 else 888` has the 565 arm in line after the depth test in the original, which is `if (depth ==
16) 565 else if (Check(...)) 888 else 565`.

Also there: a global the original reads once into a register ahead of two `&&` tests that both use it (`cmp eax, 700h
/ mov ecx, [depth] / jne`) is a local initialised from it ahead of the `if`.

Not solved in the same function: after `format == 16 && depth == 16` fails on the depth, the original still tests the
format against 32 where cl jumps straight to the failure (one byte).
