# 2026-11-19: hd67, the FindPlayer helpers' defaults, and Game/Core's calls without them (#3358)

**Done:** player.h gives `Int32 Player = -1` to FindPlayerVehicle, FindPlayerCoors, FindPlayerWanted, FindPlayerSpeed,
FindPlayerEntity, FindPlayerTrain, FindPlayerCentreOfWorld, FindPlayerCentreOfWorldForMap and FindPlayerHeading, and
`bool bReturnRemoteVehicle = false` to FindPlayerVehicle: of its 561 calls, 560 pass false (one,
`FindPlayerVehicle(CWorld::PlayerInFocus, true)`, passes true). A comment says only FindPlayerPed's is Android's.
FindPlayerCentreOfWorld_NoSniperShift keeps none: #3358 doesn't list it, and every call passes 0 or a variable.
Game/Core's 343 calls passing those defaults explicitly drop them, as `tools/check-defaults.py --check calls --path
src/Game/Core` lists them (#3365).

**Learned:** FindPlayerCentreOfWorld, FindPlayerCentreOfWorldForMap and FindPlayerHeading have no call passing -1:
they're called with CWorld::PlayerInFocus, 0 or a variable, so their default shortens nothing yet.

**Next:** the other folders, a PR or two at a time; each carries player.h's identical hunk, so they don't wait on each
other.

**Decided:** the `CMatrix m(pRwMatrix, false)` calls keep their `false`. Android's matrix.h declares `CMatrix(RwMatrix *,
bool)` with no default: ours has one only so that ProcessCommands1900To1999's implicit conversion pushes as the
original's does (matrix.h's comment), so the explicit false is Android's text.

**Later:** player.h's hunk reached main first with #3368. Main was merged into this branch (Main.cpp, Wanted.cpp and
player.cpp conflicted with #3360, #3363 and #3364): main's text taken, and Game/Core's 343 calls redone on it with
check-defaults.py.
