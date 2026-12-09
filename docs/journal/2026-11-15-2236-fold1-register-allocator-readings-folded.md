# 2026-11-15: fold1, the register allocator's readings folded into decompiling.md by hand

**Done:** the long write-ups of the colourer and what runs after it (2026-11-14 and 2026-11-15) folded into
decompiling.md's "The register allocator" as prose, each point linking its file, which stays with a `Folded into` line.

- New subsections: **Spilled and dropped ranges** (the weight rule, deferral and dropping, cl 13's cut of a dropped
  range and its byte-read immediates, where the spill store goes, VC6's reload order at a split edge from freed
  constants and first references), **Scratch registers** (the round robin after colouring, its three rules, the one
  pointer per function, turns in code the cross-jumper deletes, and how to lose or gain a turn) and **Callee-saved
  saves** (the region rule of `sw_place_saves` and the `||` return that pulls a save to the entry).
- Added to the existing bullets: tails written out in each path (0045), a store the other arm already holds (0942), a
  codeless name adds no range (1202), the zero-compare admission and the nine drafts where it wasn't the cause (2300,
  2356), a constant kept out of colouring by one use (0447, open), VC6's tie and its levers (2301, 1404, 1530, volatile
  reads 1939), the coalesced shift chain (0557) and EH's byte `$T` for an inline's bool argument (0704).
- 23 files folded here, and 15 more marked: the readings already in the text since they landed (the allocator's
  1112-1114, 2145, 2150; the inliner's 1107, 1115, 1116; 1515, 2001, 2316, both 0113s, 0251, 1541) but without the
  line, so `foldsymptoms.py` would have made rows of them too.
- docs/symptoms/README.md says the 2026-11-15 hand folds are there too.

**Decided:** the scratch-register bullet now points at the new subsection instead of saying cl hands registers out "as
it writes the code", which the round-robin reading replaced.

**Next:** the other sections' long files: the scheduler and x87, the block layout and if-conversion, operand order and
C2's temporaries, the stack frame, loops, the inliner, count-fragile functions, the debug info.
