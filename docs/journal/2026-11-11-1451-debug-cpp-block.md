# Debug.cpp's header-constant block (gc3)

**Done** (#383): `84d9f0`-`84da90`, one of the blocks docs/symptoms' 2026-11-11-0614 file left between Debug.cpp and
Directory.cpp. Its stores start at b717d4, straight after gString2, gString and the 4 bytes after it (Debug.cpp's
globals, as Android's Debug.cpp defines gString and gString2) and before Dummy.cpp's block at b717ec, so by the `.bss`
rule (2026-11-11-0730 and 1405 files) it's Debug.cpp's. Its `.rdata` constants at 863874 being followed by Directory's
string fits a Debug.cpp with no `.rdata` of its own. Debug.cpp now includes Camera.h and handlingMgr.h, and the six
match.

**Still two candidates:** `84e110` (MapStats.cpp or ModelIndices.cpp: neither has `.bss` of its own between Main's
function static and Pad's TempKeyState), `84f440` (InteriorBedroom or InteriorGroup), `84f9a0` (NetworkPC by its
`.bss`, as it follows `sm_network_up`, but NetworkPC's strings come before its 0.005 in `.rdata`, against the rule that
header constants start a file's `.rdata`), `850dd0` (no Android file between Ped.cpp and PedAttractor.cpp).
