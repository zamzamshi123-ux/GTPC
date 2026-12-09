# CEventLeaderEntryExit's constructor (#36)

**Done:** `CEventLeaderEntryExit::CEventLeaderEntryExit(CPed *)` (`43e1c0`), the copy entryexits.cpp already emits with
the original's bytes, accepted from there with no source change. Its asm label (`_ZN21CEventLeaderEntryExitC2Ev`) has
no argument, which the name check accepts.

**Left:** the rest of #36, as before.
