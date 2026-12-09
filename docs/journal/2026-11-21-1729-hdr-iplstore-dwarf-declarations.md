# 2026-11-21: hdr, IplStore.h's five DWARF declarations

**Done:** CIplStore gets `IsLoaded` and `GetFirstBuilding`, `GetLastBuilding`, `GetFirstDummy`, `GetLastDummy` with
no bodies, at libGTASA's DWARF places (IplStore.h:60 after IsValidSlot, 70-73 after IncludeEntity). Android's
`defsites.py --all` says no unit of libGTASA defines any of them, and this build has no code for them, so they're
declarations the original's header had and the bodies never existed or were never used. Found with
`tools/header-pool.py Buildings/IplStore.h`.

**Count:** +10 in every unit that reads IplStore.h. The only count-fragile one is streaming.cpp, whose 4087e0 breaks
by declaration order, not count (room ±12 and more). The full build matches.
