# 2026-12-04: a wrecked vehicle stays wrecked when its driver gets out (GTA_FIXES, from SilentPatch, sp1, #5007)

**Done.** SilentPatch's "fixed an issue where vehicles exploded twice if the driver left the car before the
explosion" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under
`GTA_FIXES` in the four places SilentPatch patches.

**Cause, in our source.** `CVehicle::RemoveDriver` starts with `SetStatus(STATUS_ABANDONED)`, whatever the status.
`CTheScripts::RemoveThisPed` and `CTaskSimpleCarSetPedOut::ProcessPed` call it and then set `STATUS_ABANDONED` again,
and `CTaskComplexCarSlowBeDraggedOut::CreateFirstSubTask`'s `PrepareVehicleForPedExit` sets the dragged-out car
abandoned (or player-disabled) too. A car that has blown up is `STATUS_WRECKED` with no health; when its driver
leaves it in any of these ways it's no longer wrecked, and the damage code can blow it up again.

**The change.** Under `#if defined(GTA_FIXES)`: `RemoveDriver` leaves a wreck's status alone; the two callers' repeat
`SetStatus(STATUS_ABANDONED)` is left out (`RemoveDriver` has just set it, or kept the wreck's); and
`CreateFirstSubTask` skips `PrepareVehicleForPedExit` for a wreck.

**Checked** headless (Linux port, i386, scratch probe on `scene-hook.patch`, not committed; only `RemoveDriver`'s part):
an Infernus made and blown up (`BlowUpCar`, status 5, health 0), then `RemoveDriver`. PC: status 4, abandoned. Fixed:
status 5. In 1500 frames after it the probe's car didn't blow up again either way (it stood still, with no driver), so
the second explosion itself wasn't reproduced; the task and script parts are only read.

**Next.** #5007's list.
