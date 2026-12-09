# Calls inlined from lines between two cases mean each case wrote the shared tail out

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: flow

**Symptom:** a switch whose cases each set up a value and then share the same tail (a subtraction and three dot products),
where the draft has the tail once after the switch, as Android's text does. The original's frame is 12 bytes smaller, it
keeps the case's result on the x87 stack into the tail, and its two copies of the tail are cross-jumped only from the
first dot product's second add. `CAEAudioEnvironment::GetPositionRelativeToCamera` (4d80b0) was a draft for that.

**Try:** `tools/locals.py` in ../gtasa-android. 4d80b0's tail is `operator-` and three `DotProduct`s inlined from lines
136, 138, 141 and 142, inside the switch's lexical block and ahead of the default case's `pPlayer` (147), with nothing
inlined after the default's own `operator+` (161). Code that both cases reach can only sit between them if each case
wrote it: r15c clang merges the second copy into the first and keeps the first case's call lines (checked on a scratch
file with the tail written in both cases: only the first case's `Dot` call lines are left). With the translation and
dot products written out in both cases it went from 405 bytes off to 69, the rest being the player test's arm order.

The line numbers place that too: `if (...pPlayer)` at 148, `CamToPlayer = ...` at 154 and the clamp at 157 leave five
lines before the vector arm and two after it, which is `if (!pPlayer) { fDistToPlayer = 0.5f; } else { ... }`; the
constant store leaves no row. That form matched. pPlayer's block starts at the first case's code, so the default has no
braces of its own (that compiles the same here).
