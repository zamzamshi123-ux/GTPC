# A reload at each test is a spilled local, not an escaping one

Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.

Family: locals

**Symptom:** the original reads a local flag from its stack slot at every test (`mov al, [esp+11h]; test al, al`), even
at two tests with no store or call between them, where the draft keeps it in a register over part of the function. It
looks as if the flag's address escapes (#2623) or something could write it between the tests.

**Try:** check the escape first: libGTASA's DWARF location list (a register or const-value list means Android's text
never takes the address) and the type (`volatile` shows in the DWARF). An escaping local doesn't give that pattern
with cl 13: its load is an ordinary memory expression, so cl hoists it into the block that dominates both tests and keeps
it in a register for both (CamControl 527fa0 with an `if (0)` call taking `&PretendPlayerInAGarage`: one load, right
after IsPointInAGarageCameraZone, serving two tests; 655 -> 746 masked). A register candidate whose ranges all lose
colouring is read from its home at each use, after CSE, which is the original's pattern. So the gap is the colouring:
find which ranges hold the registers the flag's pieces could have taken (527fa0: constant 2 in ebx, coalesced with
DoorWeAreUnder, over the ped garage tests). VC10 (Steam) keeps such a bool in memory with our text too, so it can't tell.
