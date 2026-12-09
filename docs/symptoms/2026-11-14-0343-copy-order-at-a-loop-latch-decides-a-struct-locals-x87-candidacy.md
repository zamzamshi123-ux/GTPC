# The copy order at a loop's latch decides whether a struct local's floats go on the x87 stack

Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.

Family: floats

**Symptom:** a loop-carried CVector2D (`vecA = vecB;` at the latch, read once per component in the body) whose two
floats cl keeps on the x87 stack round the loop (`fld [a.x]; fld [a.y]` ahead of the loop, `fstp st(0)` twice after
it, x87 log `x87 node _vecA$ prio=4 -> stack`), where the original keeps it in memory and copies it with two integer
registers (`mov ecx, [b.x]; mov edx, [b.y]; ... mov [a.x], ecx`).

**Try:** reorder the latch's copies. CWaterLevel::RenderBoatWakes (6ed9a0): `vec2dDirA = vec2dDirB;` FIRST, before
`fWakeWidthA = fWakeWidthB; fWakeAlphaA = fWakeAlphaB;` (Android has it last) keeps vec2dDirA in memory and takes the
masked diff from 40 to 16; putting it in the middle changes nothing. Android's line table puts all three copies on
one row (4696:16), so it can't give the order.
