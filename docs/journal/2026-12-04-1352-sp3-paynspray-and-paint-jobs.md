# 2026-12-04: Pay 'n Spray cleans the car behind closed doors, and stored cars keep their paint jobs (GTA_FIXES, from SilentPatch, sp3, #5007)

**Done.** Two of SilentPatch's garage fixes, rewritten as plain source under `GTA_FIXES` (SilentPatch for GTA SA, MIT,
by Silent, used with his permission): "Pay 'n Spray will no longer clean the car BEFORE the garage doors close" and
"fixed a bug where paint jobs would vanish from cars stored in a garage if they were stored without looking at them".

**Cause, in our source.**
- *The early clean.* In `CGarage::Update`'s `GARAGE_RESPRAY`, `GSTATE_OPEN` sets `GSTATE_CLOSING` and at once calls
  `FindPlayerVehicle()->SetBodyDirtLevel(0.0f)`, so the car turned clean in front of the player as the doors started
  to come down. `GSTATE_CLOSED`, behind the closed doors, does the respray and cleans it again
  (`pPlayerVehicle->SetBodyDirtLevel(0.0f)`), so the first one only spoils the effect. SilentPatch NOPs the original's
  store at 44acdc.
- *Paint jobs.* `CVehicle::SetRemap` only asks for the paint job's texture dictionary (`m_newRemapTxdIndex`);
  `m_remapTxdIndex` takes it in `SetupRender`, when the car is drawn. `GetRemapIndex` looks only at
  `m_remapTxdIndex`, so for a car given a paint job and not drawn since (the camera looking away), it says -1, and
  `CStoredCar::StoreCar` saved the car without one. SilentPatch replaces `GetRemapIndex` (6d0b70) with one that falls
  back to the requested dictionary when none is set yet.

**The change.** Under `#if defined(GTA_FIXES)`: `GSTATE_OPEN`'s `SetBodyDirtLevel` is dropped, and `GetRemapIndex`
uses `m_newRemapTxdIndex` when `m_remapTxdIndex` is -1.

**Checked**
- Paint jobs, with a headless probe (the Linux port with the side-by-side scene hook, built with `GTASA_FIXES` on and
  off): an Elegy (3 paint jobs) made at Grove Street, `SetRemap(0)` and nothing drawn yet: `GetRemapIndex` and
  `CStoredCar::StoreCar`'s `PaintJob` are -1 without the fix, 0 with it.
- The early clean by reading only: the two `SetBodyDirtLevel` calls and the original's bytes at 44acc0-44ace2. A
  respray wasn't played.

**Next.** #5007's list.
