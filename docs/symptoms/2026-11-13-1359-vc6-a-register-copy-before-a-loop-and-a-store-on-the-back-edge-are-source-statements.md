# VC6: a register copy before a loop, and a store on a loop's back edge, are statements of the source

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: locals

**Symptom:** under VC6 a variable sits in one register throughout ours (`lea esi, [ecx - 1]` for the counter, the
minimum's index in ecx), where the original moves it: `mov esi, eax; dec eax`, the index going from eax to esi and the
counter taking eax in place. Or the original's loop jumps back to a store into a slot that already holds the value
(`mov [esp+18h], esi` at the head of the loop), and ours jumps back past it.

**Try:** the copy is a second variable. In `_rx_rxRadixExchangeSort` (8103d0) the cap is computed in the counter and
copied: `i = 4; if (numElements - 1 < i) i = numElements - 1; minKey = KEY(... i ...); minKeyIndex = i; i--;` where
Android caps `minKeyIndex` and sets `i = minKeyIndex - 1` (29 -> 4 differing lines). The store on the back edge is an
assignment inside the loop: `_repartition`'s `savel = l;` at the top of each pass rather than before the loop (VC6 doesn't
drop it, though `l == savel` there). The last two lines, the inlined insertion sort's base/index order and a copy placed
after its test, went with `p` walking the element before the one being placed (`p = elements - elementSize;
while (KEY(p) > keyToPlace) { SWAPELEMENTS(p, p + elementSize, ...); p -= elementSize; }`), and the function matches.
