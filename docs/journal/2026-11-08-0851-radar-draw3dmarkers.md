# 2026-11-08: CRadar::Draw3dMarkers

**Done:** `CRadar::Draw3dMarkers` (585bf0, #184) matches. It's in `src/Game/FrontEnd/Radar.cpp` after the `DrawAreaOnRadar` draft. The file now includes pickups, pools, ModelInfo, specialfx and the object, cutscene object, cop and heli headers, as Android's Radar.cpp does; the pool templates need the largest classes.

**Learned:**
- `MAX_RADAR_TRACES` is `NUM_RADAR_TRACES` here.
- Android's `COLMISSIONMARKER` has no PC definition, so the contact marker's 255, 0, 0 are written out.
- `CPickup::GetCoors` comes out as a call to its out-of-line copy (4549a0) without anything special.
- The original assigns the pickup's `fVehicleTop = 2.0f` in its branch, not with the declaration.
- Both arrow heights needed their sums written per arm. That's the new symptom file.

**Next:** DrawEntityBlip, DrawBlips and DrawLegend are still free in #184.
