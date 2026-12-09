# 2026-11-19: hd67, tools/check-defaults.py, a lint for default arguments (#3358)

**Done:** `tools/check-defaults.py` checks src/'s declarations against Android's defaults, defaults on definitions or
differing between declarations, and calls passing a default explicitly (docs/decompiling.md, default arguments). Its
first report, on main at 1fba66ce2:
- android 0: Android's sources give only 13 defaults (FindPlayerPed, AbortLookAt, DeleteRwObjectsInSectorList,
  CEventVehicleCollision's, the wander and seek tasks' constructors, CTaskComplexFleeAnyMeans', ...), and each of
  those src/ declares already has it; the rest (MobileMenu's YesNoScreen) are Android-only.
- definitions 0.
- calls 585: FindPlayerPed(-1) 551, IKChainManager_c::AbortLookAt(..., 250) 16, CTaskComplexFleeAnyMeans' last
  argument 15, and one each of CTaskComplexWanderCriminal, CTaskComplexWanderStandard and
  CTaskComplexGoToPointAndStandStill::SetTarget.
- calls to check by hand 25: `CMatrix m(pRwMatrix, false)`, where the copy constructor also takes one argument (the
  types tell them apart, so they can be shortened too).

**Learned:** a grep finds 552 `FindPlayerPed(-1)` (#3358's count): the one the tool doesn't count is in a comment
(Physical.cpp). Two calls on one line are two rows. Every out-of-line definition src/'s .cpp files have at the start
of a line is parsed (8439 of 8439).

**Next:** player.h's defaults on the other FindPlayer helpers and the call sites, by folder.
