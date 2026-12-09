# rank-drafts can call a swapped x/y pair exact, and a bracket counts late temporaries where it sits

Family: order

**Symptom:** `tools/rank-drafts.py` shows 0 (or only some other) masked instructions, but `try-func.py` still says
`DIFFERS` with `data at 0 of .bss is at both <a> and <a - 4>` / `<a + 4>` lines and no differing bytes. rank-drafts
masks relocated fields, so two stores (or loads) of a vector's x and y written in the other order can give the very same
instruction bytes with the members swapped: only the relocations' offsets show it. 7086b0's second closing cut had been
written y-first for this reason (orret); the original stores x first (`List+0`, then `List+4`).

**Try:** Android's order, then fix the sums' term order with the rank arithmetic (#2727): in `a.x * I + b.x * (1 - I)`
the product with the higher rank goes first, a product ranks first + 2*second + 30h, and a `[tvN+0]` operand ranks
(N mod 4)*4000h+8, so one member's sum turns round when its address temp's number changes parity. A bracket round one
product moves the numbers that block value numbering gives the block after it; 7086b0 needed `(pFromList[0].x * Interp)`
in the x line and a bracket round the y line's second product.

**Counting with brackets** (tvhook, cl 13): a float bracket costs 1 in the function walk and 2 in block value numbering
where it sits; integer brackets are dropped by the front end and cost nothing. Inside a loop the unroller renumbers every
copy, so one whole-right-hand-side bracket in 7086b0's plane-z loop added 52 late temps to everything after it (4 walk,
8 block, the rest unroller copies), which moved the bunch loop's `C*12` temp past `pOurBunch`'s rank with four of them
and left the edges' strength-reduced temps (created earlier) alone. A dead `if (bDebug)` statement, by contrast, adds no
late temps there but adds early symbols, and a new early pool of 32 shifted every direct temp's rank and broke the
function's edges.
