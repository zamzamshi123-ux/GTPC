# 2026-11-09: Ten script.cpp drafts as equivalent (#57)

**Done:** recorded with `--equivalent`, all moved by the crack (config/rewritten.csv): `CUpsideDownCarCheck`'s
`AddCarToCheck` (4638d0), `RemoveCarFromCheck` (463910) and `HasCarBeenUpsideDownForAWhile` (463940); `CStuckCarCheck`'s
`ResetArrayElement` (463970), `ClearStuckFlagForCar` (463c40) and `AddCarToCheck` (465970);
`CRunningScript::GetIndexOfGlobalVariable` (464700); `CTheScripts::StartNewScript(UInt8 *, UInt16)` (464c90); and
`CMissionCleanup`'s `CheckIfCollisionHasLoadedForMissionObjects` (4652d0) and `RemoveEntityFromList` (4654b0). Their
comments already said the protection rewrote them; the compare finds nothing else. Source unchanged but for leaving
`NONMATCHING`. The record added three alias rows and re-sorted three others and one label, with the same contents.

**Left:** `ProcessCommands100To199`, `ProcessCommands200To299`, `CStuckCarCheck::Process` and the rest of #57, as before.
