# VC6: a sorted frame out of order by many references is the colouring, not the source

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** a RenderWare function under VC6 whose frame is over 128 bytes (so its slots are sorted by references per
byte) has the SDK object's slots with the same members but in another order, and the order the SDK object has needs
one variable to have several references fewer or more than the log gives it. 7578c0
(D3D9AtomicDefaultInstanceCallback) needs numStreams 19 -> 9, usageFlags 11 -> 8 and numTexCoords 5 -> 6; 7c9680
(_rpD3D9SkinAtomicCreateVertexBuffer) needs numStreams 5 -> 7 or 8 and n 3 -> 0. In both, the variable that moves is
one the original keeps in a register for part of its range (or doesn't), as each draft's colouring notes already say.

**Try:** fix the colouring first; the frame follows. VC6 builds its frame list after register allocation, like cl 13
(docs/decompiling.md#the-stack-frame), and counts only operands still in memory: a hooked log shows each variable's
count equal to its memory operands in the listing, give or take one that cross-jumping merged later. So ten
references are ten reads the original takes from a register, not ten statements. The SDK object's own frame sorts
are reproduced exactly from these counts by `ida/vc6frame2/kit/fsim.py`, which replays VC6's list, packing, 112-byte
repack and quicksort from the log of `kit/hk6.py` (a frame log hook on the VC6 logging copy) and matched all 49
logged frames of four RW files. An extra slot in the SDK object can be the same thing: 754e20's is a spill of
RwMalloc's result (`mov [esp+2ch], ebx`) that our colouring keeps in ebp. Only a frame whose registers already agree
(8149e0's, 314 of 321 lines are slot offsets) is a frame question, and there the SDK's slot members differ too.
