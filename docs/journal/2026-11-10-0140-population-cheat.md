# CCheat::IsPopulationCheatActive, streaming.cpp's copy (#10)

**Done:** `CCheat::IsPopulationCheatActive` (`407410`, the copy streaming.cpp emits) is accepted, with cheat.h's inline
written `if (...) return true; return false;`, as the 2026-11-09-2347 entry found it needs (the original returns
through `al`).

**Decided:** opened anyway, though that change alone moves Stats.cpp's #1259 count: on this branch `build.py` says
3 bytes differ in `ConstructStatLine`. Together with #1390's `m_bDebugCamPCOn` the two cancel and the build matches
(docs/symptoms/2026-11-10-0140-two-stats-flips-cancel.md), so landing them together needs no re-tuning.

**Left:** the rest of #10, as before.
