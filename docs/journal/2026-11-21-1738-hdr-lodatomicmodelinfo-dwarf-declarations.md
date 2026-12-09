# 2026-11-21: hdr, LodAtomicModelInfo.h's five DWARF declarations

**Done:** CLodAtomicModelInfo gets `AddLodChild`, `GetNumLodChildren`, `AddLodChildRendered`,
`ResetLodRenderedCounter` and `HasLodChildBeenRendered` after `Init`, without bodies, as libGTASA's DWARF and
Android's header have them. No unit of libGTASA defines them (Android's `defsites.py --all`) and this build has no
code for them. Found with `tools/header-pool.py ModelInfo/LodAtomicModelInfo.h`.

**Count:** +5 in every unit that reads the header; the only count-fragile one is streaming.cpp (4087e0 breaks by
declaration order, not count). The full build matches.
