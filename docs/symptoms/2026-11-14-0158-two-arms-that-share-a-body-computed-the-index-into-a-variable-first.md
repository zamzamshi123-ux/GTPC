# Two arms that share one body worked out their index into a variable first

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** the original sets a register from the tested value in each arm (`lea edi, [eax + 0ah]` / `lea edi,
[eax + 9]`) and then runs ONE body for both (`[eax + edi*8]`), where cl gives each arm its own copy with the constant in
the displacement (`[eax + edi*8 + 50h]`). `CRunningScript::ProcessCommands1900To1999` (46b460), GET_BEAT_PROXIMITY;
its old note said only a goto reproduced it.

**Try:** assign the index in each arm before the shared code, from the source value (`ActualIndex = ScriptParams[0] +
10;`, then `BeatWindow[ActualIndex]`): the arms' bodies become the same instructions and cross-jumping merges them
(`merge tail n=10`). `ActualIndex += 10;` keeps one variable in one register and gives `add edi, 0ah` instead of the
original's `lea` into a second one. A `je` where the original has `jle` after the first test is `> 0`, not `!= 0`.
