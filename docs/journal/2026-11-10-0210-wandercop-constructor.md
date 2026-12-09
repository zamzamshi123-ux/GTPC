# CTaskComplexWanderCop's constructor (#52)

**Done:** `CTaskComplexWanderCop::CTaskComplexWanderCop(int, uint8)` (`460c80`, labelled `_ZN18CTaskComplexWanderC2Eih`),
accepted from roadblocks.cpp with no source change. It's the header's inline constructor, which roadblocks.cpp,
setpieces.cpp, Population.cpp, Heli.cpp and TaskPolice.cpp all emit with the original's bytes. TaskGoTo.cpp, its unit in
functions.csv, can't: it defines `CTaskComplexWander`'s constructor (`66f450`) and inlines it into the copy. The copy
sits just before roadblocks.cpp's own functions, so that's the file it's taken from.

**Left:** the rest of #52, as before.
