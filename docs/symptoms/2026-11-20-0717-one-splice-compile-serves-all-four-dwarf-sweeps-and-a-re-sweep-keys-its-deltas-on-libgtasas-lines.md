# One splice compile serves all four DWARF sweeps, and a re-sweep keys its deltas on libGTASA's lines

Family: tools

**Symptom:** you want to re-run the DWARF sweeps (inlined calls, argument order, locals and scopes, dead stores) over
the whole tree after the kits or main moved on, and to see only what's new since the last runs.

**Try:** run them as one driver. The four sweeps (inl2's isweep2, arg's asweep, loc's lsweep, dst's dsweep) read the
same r15c splice of our function into Android's file, byte for byte, so one compile per function serves all four: rsw
(#3558, `fm/rsw/kit/csweep.py`, Android's file compiled once per worker per file) did all 17,042 matched `src/Game`
functions in about 20 minutes at 26 jobs, not four times that. Then compare each output with the union of every earlier
run's (`fm/**.jsonl`), keyed by things that don't move when our text does: kind and callee for inlined calls, the
chain, names and kinds for arguments, the item and its scope by libGTASA's line for locals, name, libGTASA's line and
values for dead stores, and kind plus original lines for line-diff hunks. Never key on our line numbers: they move with
every merged PR, and every function after an edit would come back "new". Splitting "changed" from "newly comparable"
(a function no earlier sweep could compile) tells a regression from a kit gain. In rsw nearly all new items were in
newly comparable functions, which prelude v3 and the RwRGBA shim let compile: line-diff 39 new hunks in 9 functions
(7 newly comparable), inlined calls 40 in 23 (18), argument order 15 in 7 (5), locals and scopes 98 in 28 (27), dead
stores 21 in 11 (10). Register-only argument swaps in splices that aren't identical, clang's merged duplicate inlines
and range-only location lists were noise.
