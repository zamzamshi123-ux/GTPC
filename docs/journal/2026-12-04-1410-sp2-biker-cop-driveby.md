# 2026-12-04: biker cops stop their drive-by when the chase ends (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed an issue where biker cops kept shooting at the player even after losing the wanted level" (SilentPatch
for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CCarAI::BackToCruisingIfNoWantedLevel` (carai.cpp).

**Cause, in our source.** In a chase, `CCarAI::UpdateCarAI` gives a police bike's driver (`MODEL_COPBIKE`) a sequence
of `CTaskComplexEnterCarAsDriver` and `CTaskSimpleGangDriveBy` at the player, through a script-command event, unless
its primary task is already such a sequence. When the wanted level goes (or the police back off),
`BackToCruisingIfNoWantedLevel` joins the bike to the road system and sets it cruising with the siren off, but nothing
touches the driver's sequence: the drive-by goes on, and the biker cop keeps shooting at a player who isn't wanted.

**The change.** Under `#if defined(GTA_FIXES)`: after `JoinCarWithRoadSystem`, if the driver's primary task is a
sequence that contains `TASK_SIMPLE_GANG_DRIVEBY`, it's made abortable (`MakeAbortable(driver, ABORT_PRIORITY_URGENT,
NULL)`), as SilentPatch does at that call.

**Checked** by reading only: the sequence's setup in `UpdateCarAI` and the cruise switch. It wasn't played (a chase
with biker cops isn't something the headless scene can set up).

**Next.** #5007's list.
