# The walking-pointer pair flag is the latch copy's last-use mark, and clearing it gives 5dad00's three pointers

Family: loops

**Symptom:** the original walks two or three pointers with the same stride, stepped together at the latch from one
stride temporary (`mov eax, 5Ch; add edx, eax; add ecx, eax; add esi, eax`), where ours merges them into one pointer
with `lea`s ([11-17-1131](2026-11-17-1131-walking-pointers-stay-apart-only-when-stepped-by-hand-in-other-blocks-or-apart.md)).

**What the flag is (C2 13.00.9466, read in C2 and checked with hooks):** each candidate of the pairing routine
(10742b27) defines an induction temporary S, and S's step at the latch is two tuples, `t = S + stride` and the copy
`S = t`. The "+21h&10h" flag the routine tests is on the copy's SOURCE operand (the use of t), and it means "last use
of t". A pair is refused when neither candidate has it (both clear), and also when one is clear and the other is in
the C824 set: the merge goes into the candidate that is free of both, so a pair with no such candidate stays apart.
The C824 set only fills in the unroller, so for loops that don't unroll only the flag matters.

**Proof that it's the lever for 5dad00:** a probe on the logging compiler that treats the flag as clear for every
candidate (a wrong program, used only to find the requirement) on Android's form of the loop (`for (TriIdx = 0;
TriIdx < numTriPlants; TriIdx++)`, the step in the `for`, not at the top of the body) gives the original's head
(`lea ecx, [esi+18h]; lea edx, [esi+0Ch]`, both stored to slots) and latch (`mov edx, [slot]; mov ecx, [slot];
mov eax, 5Ch; add edx, eax; add ecx, eax; add esi, eax`) exactly. The draft's `while` with `TriIdx++` near the top
puts the steps at the top instead, with immediates. What's left is the counter: the probe still counts down (`dec`),
where the original keeps TriIdx and compares a copy of it with numTriPlants read again from its slot. So 5dad00 needs
two things: the flag clear on all three pointers' latch copies, and a counter C2 keeps.

**Where the mark comes from (open):** the latch copies of the three pointers are made after the loop's liveness walk
(C2 1070b105, run per loop just before the loop optimiser), which never visits their operands, and an operand copy
(10701b39) clears the flag. So something later sets it. The counter's own copy (`TriIdx = t`) is marked by that
liveness walk; disabling that mark clears the counter's flag but not the pointers', so the pointers' mark doesn't come
from the counter's either. Source forms tried, on tiny cases and 5dad00, all leave the mark on: the step's value used
after the loop (`for (i = 0; i < n; i = j) { j = i + 1; ... } gi = j;`), `gi = ++i`, `k = ++i` tested in a
do-while, `i = i + 1`, `do ... while (++i < n)`, a volatile limit, an address-taken counter (a `volatile` counter
makes no walking pointers at all).

**Try:** find the writer that sets +21h&10h on the latch copies between the liveness walk and the pairing (one of the
`or byte [x+15h], 10h` sites outside the liveness walk, hooked one at a time with the copies' operand addresses, which
are the same from run to run), then the source shape that skips it. Kit: `~/.cache/gtasa-pc/helpers/dad6/`
(`ivhook2.py` adds an `ivdef` line per candidate with S's latch copy, its operands and their flag bytes; `lvhook.py`
logs every liveness use check; `cphook.py` logs operand copies that carry the flag; `w1.py` the Android `for`
variant; restore with `ivhook.py <wt> restore`).
