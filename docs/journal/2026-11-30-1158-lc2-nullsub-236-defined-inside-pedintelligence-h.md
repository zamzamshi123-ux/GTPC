# 2026-11-30: script.cpp's nullsub_236 defined inside PedIntelligence.h (#4475, FAKEMATCH #4561)

**Done:** script.obj's CPedIntelligence::FindTaskPrimaryByType (463500), one of #4475's copies out of order, is in
place. The original's run is CDecisionMaker::SetDefault (4634d0), the stub nullsub_236 (4634f0), then
FindTaskPrimaryByType: the stub's body was parsed inside PedIntelligence.h. It is now defined there, right after
SetDefault, under `#ifdef SCRIPT_DEFINES_NULLSUB_236`, which script.cpp alone defines ahead of its include. That's an
invented form (a non-inline definition in a shared header turned on by one unit), so it's tagged FAKEMATCH under its
own cleanup issue, #4561 (standing approval (1)). Measured on main 364482f9f:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2) | 82 in 24 objects | **81** in 24 (1 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 6,011 bytes differ | **5,977** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes (Stats 55a780 -0..+2, one wider than the
file's). The define is preprocessor-only, so no other unit's symbols change.

**Learned:**
- nullsub_238 (4650e0) has no such place. The original has it between CDecisionMaker() (4650a0) and
  CDecisionMakerTypes() (4650f0), both in the run of late copies after CMissionCleanup::DoFadeScrewUpCheck. Moved to
  each of script.cpp's 144 top-level places (one-unit compiles scored as seq2 does), it sends itself out at 127 of them
  (GetAt, GetIndex and CDecisionMaker() then come in place) and changes nothing at the other 17. Moved to each of
  PedIntelligence.h's 22 top-level places under the same kind of define, the same. An own function doesn't join the
  late copy run, so those three copies stay out.
- Nothing in the exe refers to either stub (no absolute or relative reference). CDecisionMakerTypes()'s
  vector-constructor call pushes CDecisionMaker() and ~CDecisionMaker (4650a0, 4634c0), not 4650e0.

**Next:** script.obj's EnableControlsScript (Pad.h; fpa's journal measured its window empty under the short `.pch`)
and nullsub_238's three copies stay.
