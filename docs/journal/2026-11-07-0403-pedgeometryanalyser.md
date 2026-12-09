# 2026-11-07: CPedGeometryAnalyser from source

**Done:** 25 functions of #238 from Android's PedGeometryAnalyser.cpp, and 12 drafts with what differs on each.

**Learned:** the order of the file isn't Android's, so addresses went by callees and size, and three first guesses were wrong: 5f3590 is GetNearestPed, 5f3730 ComputeMoveDirToAvoidEntity and 5f3970 IsEntityBlockingTarget. ms_fTargetRange and ms_fClearTargetSearchDistance are read from memory, so squares that Android's source folds stay as products.

**Decided:** ComputeEntityHitSide's three-argument form is at 5f1450, in the PedFight chunk's range, so it stays a draft-less `#ifdef` here. ComputePedShotSide isn't placed yet. The class of event at 5f6190 and the stubs around it stay in asm, as the chunk's source doesn't have them.

**Next:** the near misses first: LiesInsideBoundingBox (4 bytes), SegmentPlanesUncached and IsEntityBlockingTarget (8), CanPedJumpObstacle (13).
