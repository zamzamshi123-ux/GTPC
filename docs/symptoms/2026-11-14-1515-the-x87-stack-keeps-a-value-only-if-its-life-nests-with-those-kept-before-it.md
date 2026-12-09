# The x87 stack keeps a value only if its life nests with those kept before it

Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.

Family: floats

**Symptom:** the original stores a float temporary to a stack slot and loads it back (`fst [esp+60h]; fstp member;
fld [esp+60h]`) where the draft keeps the value on the x87 stack (`x87 node ... -> stack`), or the other way round,
and brackets, operand orders and the statement's own spelling don't move it.

**Try:** look at what the other kept values do during that value's life, not at the value. cl 13's allocator takes the
float ranges in priority order and keeps one only if it nests with those already kept (docs/decompiling.md, "The x87
stack", the verdict's four rules): a kept value defined while it is live and still live at its last read (above it), or
a second kept value under it that dies while it is live, spills it. So the fix is where a neighbouring assignment sits.
`CCam::Process_M16_1stPerson` (5105c0) matched this way: the original's spill of the new StickAlphaOffset is the blend
written as `BetaSpeed = ...; AlphaSpeed = ...; StickBetaOffset = BetaSpeed; StickAlphaOffset = AlphaSpeed;` (Android
chains `StickBetaOffset = BetaSpeed = ...` per axis), which puts the copy into StickBetaOffset inside the new alpha's
life: the old beta temporary under it dies there and StickBetaOffset's range is defined above it, and both refuse it.
Small cases: two locals defined and read back first-in first-out both stay (one crossing, repaired by moving the first
one's last read down); three in that order spill the third (two crossings); one crossing where the other value's last
read is in both arms of an `if` spills too.
