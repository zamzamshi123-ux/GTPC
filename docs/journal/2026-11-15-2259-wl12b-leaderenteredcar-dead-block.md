# 2026-11-15: ComputeResponseLeaderEnteredCar matches with a dead flag block; two drafts measured (wl12b)

**Done:** 5f8900 `CGroupEventHandler::ComputeResponseLeaderEnteredCar` matches with a one-statement dead debug-flag
block before the followers' SetDefaultTask, tagged FAKEMATCH (#2707). Its only difference was the order of the inlined
SetTask's two GetTaskType calls; the block renumbers the inlined copy's temporaries (symptom
2026-11-15-2259). Its funclet 83e0a0 goes with it.

**Measured, not applied:** 4caea0 `D3D9RasterClearGeneric`: three levers each fix their gap (a goto to the zbuffer
case's `return TRUE` for `return result`, x/y per depth branch plus one dummy local for topRaster, a volatile read of
pixels at the unlock for the frame), together 75 -> 32 diff lines, but the target still isn't kept in ebp through the
32/16 loops; the note above the draft says what the original's target does. 51b850 `Process_DW_BirdyCam`: gotos to a
shared `gbExitCam` tail give identical code and volatile curTime reads make it worse, so its requirement 2 needs
another lever.
