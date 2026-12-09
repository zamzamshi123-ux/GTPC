# 2026-11-10: CTaskSimpleDoHandSignal::ProcessPed matches; two TaskGangs drafts looked at

**Done:** #259's `CTaskSimpleDoHandSignal::ProcessPed` (`660940`), zsrv's draft, matches with one `return false` at the
end ([the symptom](../symptoms/2026-11-10-1946-one-trailing-return-false-shares-its-epilogue.md)).

**Tried and left:** `CTaskComplexTrackEntity::CalcTargetPos` (`65f780`), still 6 bytes off in the epilogue: the two
x87 values `MagnitudeSqr` leaves are popped between `pop esi` and `pop ebx` in the original. `Magnitude2DSqr()` without
the `z = 0` gave the same bytes. `CVehicle::ProcessBikeWheel` (`6d73b0`, #22) is still 5 bytes off: passing the force
as a temporary (81 bytes off) and a named cross product (0x83e bytes) were both worse.
`CTaskComplexProstituteSolicit::ControlSubTask` needs `GetNearbyPeds` out of line in this file alone, which a header
change can't give without moving every other caller.

**Next:** the seek instance's drafts (665080, 665760), which are register allocation.
