# A default set before a test decides which case's tail cross-jumping keeps

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** in a script switch, several cases' `mov [flag], ...; push; call UpdateCompareFlag; xor al, al; jmp` tails
are merged into one copy where the original keeps each case's own, and a case stores its TRUE before a pool lookup
(`mov byte ptr [esp + 0x54], 1` ahead of the call) where the original stores it after both tests. The blocks log shows
every `merge tail ... kept jmp@` going to that case's copy. `CRunningScript::ProcessCommands200To299` (469390).

**Try:** store the value in each arm where the original does (`if (p) { if (...) flag = x; else flag = TRUE; } else
flag = TRUE;` in place of Android's `flag = TRUE;` before the test). Cross-jumping then keeps another case's tail (here
IS_PLAYER_DEAD's, as in the original) and the other tails come out as the original's: 469390 matched with only IS_CAR_DEAD
changed, from 22 differing instructions in five other cases. When a switch's shared tails are wrong in many cases, look
for the one case whose copy every `kept jmp@` names, and fix that case first.
