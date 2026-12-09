# A bracket round a whole quotient puts a #615 node between the fidiv and its fstp

Family: floats

**Symptom:** the result's `fstp` of a long x87 division (`fidiv`, `fdiv`) issues one or more integer instructions
later than in the original. A `movsx`/`mov` that was readied during the division goes first, and the store follows.
The draft's line has a bracket round the whole right-hand side, `x = ((float)a / (float)b);`.

**Why:** the outer bracket is a #615 paren node in cl 13's scheduler region. It sits between the divide and the store,
on unit 0 (integer and pseudo nodes). Its priority is low (height and successors only, no memory-read bonus), so any
integer node that's ready in the same cycle wins unit 0 first, and the store waits for the paren node. In 436540
`CCarCtrl::UpdateCarOnRails` the node (prio 116736) was ready at cycle 42. It lost cycle 48 to DirXb's `movsx`
(173056), which the `imul` held until then. The simulator (#2528's kit, `simulate()` on the logged region with that node
removed and its edges joined) gave the original's order: fstp, fild, movsx, mov, movzx, fild.

**Try:** run the region through the simulator with the paren node dropped. If that gives the original's order, move
or remove the bracket. Brackets elsewhere in the expression (`((float)a) / (float)b`) put their node on the operand,
not between the divide and the store. Like any bracket, this changes C2's temporary count by one, so re-check the
count-sensitive operand orders further down. In 436540, Android's unbracketed form changed a later fold, and the
numerator's bracket was the one that matched together with the dead block (FAKEMATCH #2730).
