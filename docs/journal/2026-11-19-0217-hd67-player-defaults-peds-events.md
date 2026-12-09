# 2026-11-19: hd67, Game/Peds', Game/Event's and Game/EventHandler's calls without explicit default arguments (#3358)

**Done:** the 106 calls of Game/Peds (48), Game/Event (33) and Game/EventHandler (25) passing a default explicitly
drop it, as `tools/check-defaults.py --check calls` lists them: the FindPlayer helpers' `-1` and FindPlayerVehicle's
`false`, and EventHandler.cpp's 14 `new CTaskComplexFleeAnyMeans(..., CTaskComplexSmartFleeEntity::
ms_fEntityPosChangeThreshold)`, Android's default. No other value changes. Kept: the 4 `CMatrix m(pRwMatrix, false)`
(Android's constructor has no default).

**Learned:** EventHandler.cpp passes `CTaskComplexSmartFleeEntity::ms_fEntityPosChangeThreshold` last to 52 calls, but
only those 14 are CTaskComplexFleeAnyMeans': the rest are other constructors whose last parameter has no such
default. A text replace would have dropped all of them; go by the lint's lines.
