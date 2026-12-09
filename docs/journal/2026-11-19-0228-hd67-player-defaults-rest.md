# 2026-11-19: hd67, the last folders' calls without the FindPlayer helpers' defaults (#3358)

**Done:** the 85 calls left in Game/Weapons (28), Audio (12), Objects (11), Animation (11), Collision (7), Effects (6),
Buildings (5), SaveLoad (2), Interiors (2) and ModelInfo (1) passing the FindPlayer helpers' `-1` or
FindPlayerVehicle's `false` explicitly drop it, as `tools/check-defaults.py --check calls` lists them. No other value
changes. Kept: the 3 `CMatrix m(pRwMatrix, false)` (Interior.cpp's two, ProcObjects.cpp's), as Android's constructor
has no default.

**Next:** with #3367 and #3375 in, the lint's calls section is empty and only the 25 CMatrix calls are left to check
by hand, kept on purpose. Its android and definitions sections were empty from the start.
