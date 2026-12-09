# 2026-11-19: hd67, Game/Control's calls without the FindPlayer helpers' defaults (#3358)

**Done:** Game/Control's 744 calls passing a default explicitly drop it, as `tools/check-defaults.py --check calls --path
src/Game/Control` (#3365) lists them: the FindPlayer helpers' `-1` and FindPlayerVehicle's `false` (with player.h's
defaults, the same hunk as #3367's), conversations.cpp's `AbortLookAt(pPed, 250)` and script10.cpp's
CTaskComplexFleeAnyMeans `ms_fEntityPosChangeThreshold`, both Android's defaults. No other value changes; the
lint finds none left in the folder.
