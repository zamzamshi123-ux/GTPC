# VC6 leaves stores through one pointer unordered; a pointer stepped per store chains them in address order

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: order

**Symptom:** a RenderWare draft (VC6) has every instruction and register of the original, but in a run of stores
through one pointer (`mov [esi-10h], edx` / `mov [esi-0ch], eax`) two of them come in the other order, and a call's
`add esp` sits a few instructions away from the original's. The original stores in address order. In the scheduler log
the two stores have no edge between them, and the one whose register is reloaded for the loop counter right after
(height 11) is issued before the other (height 10).

**Try:** VC6 tells stores through the same pointer value apart by their offsets, so it adds no dependence between them
and the scheduler orders them by height. A pointer that is stepped (`p++`) is a new value, and a store through it gets
an edge from every store before the step. So a destination stepped a row at a time chains the rows but leaves each
row's four stores free, and a `float *` stepped one element at a time (`*p++ = a; *p++ = b; ...`) chains every store, in
the order written. With the steps folded into one induction pointer the code is the same, but the stores keep the source
order.

`_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0) went from 10 lines off to a match when its transposing helper wrote the
twelve constants through `RwReal *constant` stepped per store instead of an `RwV4d *` stepped per row: in all three
loops the stores then came in address order and each call's `add esp` moved to the original's place. In the log's
`sched node` lines each store now lists every later store as a successor. So for a store-order gap, check the stores'
`succ:` lists before adding brackets: if they don't include each other, how the pointer is stepped is the lever.
