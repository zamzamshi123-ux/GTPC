# A frame off everywhere can be one float assigned to the wrong local, which libGTASA's location lists name

Family: locals

**Symptom:** a draft with the original's instructions whose sorted frame is off from the first float on: 163 masked
lines in `CAutomobile::PreRender` (6aab50), 27 slots, three 4-byte groups and a vector slot in another order, and two
x87 orders (an `fadd` one place early, an argument stored and reloaded with the dot product kept under it) in the tow
truck's arm. `frame-model.py original` put the original's fRotAngle and the second ASin's result in one slot (0x50),
where ours had the result in fTempDist, packed with 24 two-reference temporaries.

**Try:** read the arm's locals in libGTASA's DWARF (`llvm-dwarfdump --name=fRotAngle`) and its columns. fRotAngle's
location list was `s16` up to the `vsub` after the first ASin, then that `vsub`'s `d0`: the subtraction is a store into
fRotAngle, at column 15 of its line, a compound operator's column (`fRotAngle += CMaths::ASin(fTempDist /
TOWTRUCK_WIRE_LENGTH)`, with '/' at 41 and the constant at 43). A `+=` that clang turned into `asin - fRotAngle` had a
negation ahead of it, which PC keeps (`fmul -1` stored back). fTempDist's two `d0` ranges each end at a `vdiv` or `vneg`,
so it's the dot product. The second line's left-hand side has nine characters ('-' at 30): fTempDist there was 117
lines off, and fRotAngle gave every slot, both x87 orders and the instruction count at once. fTempDist then has only x87
ranges and leaves the frame, and fRotAngle's two more references move it ahead of a 7-reference variable in the list.
