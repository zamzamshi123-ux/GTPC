# A bracket round an int-to-float cast is a scheduler node, at the head of the block that uses it

Folded into docs/decompiling.md#the-scheduler on 2026-11-15.

Family: order

**Symptom:** one instruction issues a slot early near the end of a capped region (82 `sched node` lines), the rest of
the region the original's. `CCarCtrl::GenerateOneRandomCar` (430050): SetCoors.z's `mov ecx, ebp` came before the first
product's `fmul; fstp`, where the original has it after them (9 bytes).

**Try:** replay the region in the #2528 simulator (`ida/sched/kit`, `sim.py`/`whatif.py`'s `truncate()`) with the cut
one node earlier: if that alone gives the original's whole region, any extra node in the block ahead of the cut will do
(here 647 of the single-node insertions the simulator tried kept the rest of the region the original's), so look for a
natural one with libGTASA's columns (`tools/line-diff.py`) anywhere in the block rather than near the difference. Here
Interp's row 1440 (conversion, `-`, `/` at 24/57/100) fitted no text at one offset until the numerator was
`((float)(CTimer::GetTimeInMilliseconds() - TimeToLeaveLink))`; `(float)(...)` alone or Android's implicit form miss
the `/` by one. Those brackets round a cast, with no float arithmetic inside, are a `#615` all the same, and cl puts it
at the head of the block after the unsigned conversion's `jge; fadd 2^32` (node 1, ahead of the fdiv), so the block's
first region ends one instruction earlier and the `mov` falls into the next region (match). The same function also
summed five `int32` globals in the reverse of Android's order, which the masked diff can't show: try-func's `data at 10
of .bss is at both 9690a8 and 969098` was the only sign, and Android's order matched.
