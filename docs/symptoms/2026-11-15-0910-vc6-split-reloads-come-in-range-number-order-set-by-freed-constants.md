# VC6's reloads at a split edge come in range-number order, which the freed constants set

Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.

Family: locals

**Symptom:** a RenderWare draft (VC6) has every instruction of the original, but two reloads from stack slots
(`mov esi, [esp+28h]` and `mov ebp, [esp+1ch]`) at the join after a loop come in the other order. In the scheduler
log they sit in a region of their own with the same priority, so they issue as inserted. Declaration counts inside the
function, the order of the statements and the order of the locals don't move them.

**Try:** this order isn't the scheduler's. It's set by range numbers, and those come from the function's unused
constants, so the lever is the front-end symbol numbers of the globals and functions the function names.

1. When a register pick hands back ranges to spill, VC6 splits them (C2 10744286). It walks the spilled ranges in
   ascending range number, and gives every piece a new range (10706413 via 1070637F). Then, for each edge where a piece
   starts in a register and its value is in memory on the other side, it inserts a load (op 612) just before the end of
   the predecessor block. It goes through the new pieces in ascending range number (10706474), so the loads end up in
   that order.
2. A new range takes its number from a free list, newest first (a freed range keeps its number), or the next new number
   if the list is empty. So the new pieces keep the order of the old range numbers when the free list is in ascending
   order, which is the usual case.
3. The old ranges were numbered by the same free list when the colourer started: variables in symbol-number order
   (parameters first), and the free list holds the constant temporaries that no code used. Those are let go bucket by
   bucket, 0 to 63, as in the "symbol number mod 64" symptom (2026-11-12-1507). So the first tracked variable gets the
   number of the LAST constant let go, the second variable gets the number of the one let go before it, and so on.

So two reloads at a split edge come in the order of their variables' first range numbers, and with freed constants
those can run the other way to the variables' own order. To turn them round, change which constant temporaries are
let go last, which means moving the symbol numbers of the globals or functions involved (mod 64).

Checked in `RpClumpClone` (749f70) with two logging hooks, one on the 612 loads (1070677C) and one on range creation and
freeing. The constants let go are 2, 5, atomicTKList (bucket 14), clumpTKList (15) and DestroyClumpCamera (59). That
puts clump (symbol 1) in range 4 and the clone status (symbol 4) in range 2. The split renumbers them 15 and 11, and the
loads at all three loop exits come out 11, 15, 19, 36: the status first. The predicted fix holds. With 5 to 20 unused
declarations after `_rpClumpLightExtOffset` (DestroyClumpCamera's bucket 0 to 15, let go before the TKLists), or with
the two TKList externs swapped, RpClumpClone matches. 1 and 3 declarations (buckets 60 and 62) leave it 2 off.
7ffff0's two reloads come from the same pass: image is the first tracked symbol, and height is the eleventh, past the
freed constants, so it gets a new and higher number and always loads second.
