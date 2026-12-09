# 2026-11-12: the replay matrices through the plain getter, the free-fall bomb as Android's (fm13)

**Done**
- #1066: `CPacketVehicleUpdate::Extract` (45ba90) and `CReplay::ProcessPedUpdate` (45ca70) copy the old matrix as
  `CMatrix OldMatrix(pVehicle->GetMatrix())` / `(pPed->GetMatrix())`, without the const casts. Both match on current main.
- #1161: `CVehicle::PossiblyDropFreeFallBombForPlayer` (6e07e0) is Android's text, matching.

**Learned**
- docs/symptoms/2026-11-11-2331, updated: a tag's natural form can come right on a later main with no named cause.
  Retried on current main and still off: #1153 (4 bytes), #1163's loop forms (commented), #1227 (16), #1590 (2),
  #1640 (4), #1678 (12), #1689 (Android's rand test), #1712 (15), #1814 (41), #1212's first overload (3), and the
  bare DotProduct calls of #1092, #1719, #1763, #1776, #1782, #1829 and #1188's sum, all as their issues say.

**Left**
- `FireHeatSeakingMissile` (6e05c0), which #1161 names as the same family, is a Vehicle.cpp draft (zsrv's area): not tried.
