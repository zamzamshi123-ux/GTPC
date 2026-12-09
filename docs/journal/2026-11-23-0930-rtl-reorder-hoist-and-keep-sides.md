# 2026-11-23: #3750 (rtl) reorder.py's --hoist and --keep-sides, from cam's Camera.cpp order

**Job:** fold the technique of cam's #3921 (Camera.cpp 82 to 31 out of place) into `tools/reorder.py` as options,
in place of cam's scratch scripts `hoist.py` and `gen2.py`. Only tools/ and docs change.

**Done:**
- `--hoist`: before the search, every non-function item between the file's first function and its first count-fragile
  one (the last function, in a unit with none) goes just before the first function, in its order. An item stays
  where it is, and the items under it only go up to the first function after it, when it's a directive other than a
  `#define`, a `#define` of a name the file defines twice or `#undef`s or that the functions it would pass use, inside
  an `#if`, or when it names a prototype-less free function defined above it. The gathered text has to be a
  permutation of the file's lines, pass `try-func.py SOURCE`, and give an object whose `.data` and `.bss` symbols come
  in the same order (static guards by their scope; `$` labels left out); otherwise the file is left as it was. On
  main's Camera.cpp it gathers 222 items, the same ones in the same order as cam's `hoist.py ... data`: the block
  ahead of the first function is cam's but for the three comments cam wrote or reworded.
- `--keep-sides`: the model's placement rule gets cam's constraint, every function on its side of each count-fragile
  function of the file (count-windows.py's `FRAGILE`, imported as data-map.py and header-pool.py do), and the address
  order candidate is taken within each side.

**Measured** (`reorder.py --hoist --keep-sides --dry-run --time 300`, on 9300fdad8, nothing written):
- Camera.cpp: 222 items gathered above line 5807 (ProcessArrestCamOne, 518500), the object 82 out of place with
  them gathered and its `.data` and `.bss` in their order. Neighbour search 29 predicted, 29 compiled (6 s); full
  search 29 predicted, 29 compiled with 47 groups moved (53 s); address order within the sides 34. Would go from 82
  of 221 to 29, every function matching, with the same guard renamed as cam's
  (`?$S16@?1??KeepTrackOfTheSpeed@...` to `?$S37`). cam's order is 31: the full search finds two more.
- Vehicle.cpp (ord3: model mispredicts, no better order at 63): 62 items gathered (no fragile function in the unit),
  data in its order; neighbour and full searches 42 predicted, 43 compiled; address order 51. Would go from 63 of 172
  to 43.
- streaming.cpp: 61 items gathered above line 733 (its first fragile function); 3 of 129 before and after, no better
  order (the model's searches predict 3).
- PedAttractor.cpp (the most items between functions, 85): already 0 of 45.
- VehicleModelInfo.cpp (ord3: model mispredicts, at 5): 12 items gathered; full search 2 compiled. Would go from 5 of
  78 to 2.
- Bike.cpp: 64 items gathered; 2 of 44 to 1, one guard renamed (`?$S15@?9??ProcessEntityCollision@CBike@@...` to
  `?$S25`).
- Shadows.cpp (4 items) and entryexits.cpp (1) stay at 1 each, PedIntelligence.cpp at 16 of 137: no better order.
- Every gathered text passed try-func with its `.data` and `.bss` in their order: no unit here hit a check.

None of these orders is written: ord4 has the sweep of src/. Camera.cpp's is #3921's.

**Learned:**
- The gathering is what Vehicle.cpp and VehicleModelInfo.cpp were missing too, not only Camera.cpp: ord3 put both
  down to the model mispredicting, but with the declarations ahead of the functions the search gets 63 to 43 and 5
  to 2. Running `--hoist` over the units the last sweep gave up on is worth it.
- `--keep-sides` didn't cost Camera.cpp anything against cam's: the full search under it finds 29, two better than
  #3921's 31, so cam's order is not the constraint's best.

**Next:** ord4 (or the next sweep) can run `reorder.py --hoist --keep-sides` over the units still out of place; on a
count-fragile unit, build.py and the count windows after, as always.
