# 2026-12-04: a new plane's spawn point is tested against the buildings around it (GTA_FIXES, from SilentPatch, sp1, #5007)

**Done.** SilentPatch's "slightly improved the spawning logic of planes" (SilentPatch for GTA SA, MIT, by Silent, used
with his permission), rewritten as plain source under `GTA_FIXES` in `CPlane::FindPlaneCreationCoors` (Planes.cpp).

**Cause, in our source.** `FindPlaneCreationCoors` (the ambient planes, `CPlane::DoPlaneGenerationAndRemoval`) raises
the spawn point in steps until the line to the target is clear and `CCollision::CheckCameraCollisionBuildings` finds no
building touching a 15 m sphere there. That function's first two arguments are a sector's numbers (its other caller,
`BuildCacheOfCameraCollision`, loops over sectors), and PC passes `pCoors->x` and `pCoors->y`. `CWorld::GetSector`
clamps them, so every test looked at one of the map's corner sectors (119 or 0 on each axis), where nothing is: the
building test always passed, and only the line of sight kept a plane out of the buildings.

**The change.** Under `#if defined(GTA_FIXES)`: the position goes through `SECTOR_FROM_COORD`, as the camera's own
collision code does, before the call.

**Checked** headless (Linux port, i386, scratch probe on `scene-hook.patch`, not committed): the frame after the
scene's ready point, at Grove Street, the probe calls `CheckCameraCollisionBuildings` with a 15 m sphere both ways at
five points. PC's way (position for sector) finds no building at any of them; the sector's way finds the houses at the
four at street level (sectors 109,26 and 110,26) and nothing at 120 m. A plane spawn itself wasn't watched (the
generator picks its points at random).

**Next.** #5007's list.
