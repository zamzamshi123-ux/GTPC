# A store the other path already holds raises a variable's colour priority

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** two variables of a function swap callee-saved registers (here ebx and ebp), and the original runs a store
of a value the variable already holds on some path: in `CInformGroupEventQueue::Add` (4b7cd0) the original's
`IsMember` true path goes through `xor ebx, ebx` (iTime = 0) although iTime was set to 0 before the test, where
Android's nested ifs (`if (!IsMember(...)) { if (...) iTime = 5000; else iTime = 0; }`) jump straight to the `Set`.

**Try:** write that store in the source, as its own arm (`} else iTime = 0;` on the outer if). cl adds no store the
source lacks (#2097), and before cross-jumping merges the two `xor` arms, the extra block counts in #2451's colour
priorities: iTime went from 17 to 21 and the slot (live through the block unreferenced) from 19 to 17, so iTime is
coloured first and takes ebx, as in the original. libGTASA's row for that zero is at line 0 (W2: clang merged two
copies of the statement). The same function needed the rest of the body nested under `if (iFreeSlot != -1)` with
`return false` after it (libGTASA's nesting) for the loop to keep its own `return false` copy.
