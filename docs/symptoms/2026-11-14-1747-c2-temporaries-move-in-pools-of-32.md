# C2's temporary numbers move in pools of 32, and a pointer load's rank turns over every 4

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a commutative operation takes its operands the other way round from the original, and the commute log
shows two C2 temporaries whose ranks (64 x the number, mod 0x10000; x256 + 8 through a pointer) need a shift of
several dozen to cross. Removing statements one at a time doesn't move the numbers, but two at once does by 32.

**Try:** measure with a logging compile cut after the function (the numbers are per function). In
`CCarCtrl::UpdateCarOnRails` (436540) one `SetMoveSpeed(CVector(0.0f, 0.0f, 0.0f))` statement is worth exactly 32,
the wait case's two timer reads 32 together and 0 alone, Interp's outer brackets 1, an unused local or a scope brace 0:
so the shift has to come in whole pools, and a count of one or two nodes can't make it. A load through a pointer ranks
`(n * 64 * 256 + 8) & 0xffff`, which only depends on n mod 4 (c008, 0008, 4008, 8008), so one extra node anywhere
turns such a sum round: in `CCarCtrl::GenerateOneRandomCar` (430050) the Dist test's bracket (which libGTASA's columns
show) turns two `FindNodePointer(FromNode)` sums round, and one more symbol on top (a probe) gives them back along
with the Density test's loads.
