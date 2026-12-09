# Where a search loop copies its result decides the loop's registers and slots

Family: locals

**Symptom:** a search loop (`for (...) { Temp = ...; ...; if (ok) { Found = Temp; break; } }`) is coloured differently
from the original throughout the loop, not just at the copy. The loop counter's head piece is missing: the original
starts `xor ecx, ecx` / `mov [counter], ecx` / `jmp` past a `mov ecx, [counter]` that only the back edge reaches, and
the draft reloads the counter in each arm instead. `Found` comes out in a register with a `mov bp, dx` or
`mov bp, [slot]` / `jmp` in each success block, where the original stores `Temp` straight into a slot that the shared
tail reloads (`mov bp, [esp+58h]`). The draft is also a few bytes short.

**Try:** move the copy up to right after `Temp`'s assignment, so it runs on every pass (`Temp = ...; Found = Temp;`),
and leave the success block with only the flag and the `break`. In CCarCtrl::PickNextNodeRandomly (42de80) this,
applied to all three neighbour loops (with loop 2's flag clears also moved ahead of `TempLink =`), removed every register and slot difference (rank-drafts 108, all of it but the x87 order, and the 14 missing bytes
that came with them). Moved in only one or two of the loops, it made the others worse (a head piece appeared in loop 2, which the
original lacks), so try every combination. Android's text has the copy in the success block and libGTASA gives neither
variable a location, so the moved copy is an invented form (FAKEMATCH #3014). The 13 left were the long-link test's
x87 order. Five more locals-class symbols, placed anywhere in the function, fixed it: they move the split GetCoors().y
fields' numbers up by a pool of 32, and the add's commute ranks then sort the x term first (2946.. -> 2978..).
