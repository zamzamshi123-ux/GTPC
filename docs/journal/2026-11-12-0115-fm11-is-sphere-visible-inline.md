# fm11: CCamera::IsSphereVisible's two-argument form is a Camera.h inline

## Done

- #745 and #909: `CCamera::IsSphereVisible(const CVector &, float)` is an inline in Camera.h, with PC's body (no sphere
  map test) in Android's if/return form. Its copy at 420d40 is now carctrl.cpp's (its first emitter: the copy sits in
  carctrl.cpp's run of inline copies), and Camera.cpp's out-of-line definition is gone. The eight written-out sites
  (pickups, entryexits, script, Ropes, Entity, specialfx, WaterLevel twice) call it as Android does, with Android's
  arguments (Entity's `GetBoundRadius()`, WaterLevel's `(X2 - X1) * 0.71f`, specialfx's temporary `CVector`).
- `CPopulation::AddDeadPedInFrontOfCar` (612cd0), a draft only for this inline, matches.
- Two FAKEMATCHes stand in for eight: `CSkidmarks::RegisterOne`'s two searches as `while`s (#1803), the one site that
  scored under `inlT` where the original calls; and `CStuckCarCheck::AttemptToWarpVehicle`'s last test turned round
  (#1883, new), as its inlined `return false` otherwise gets a copy of its own.
- The header change flips the Stats.cpp (#1259, 3 bytes in `ConstructStatLine`, 55a780) and PedGroup.cpp (#1602,
  9 bytes in `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks`, 5f8180) pads. With four more declarations
  ahead of Stats.cpp's and sixty more ahead of PedGroup.cpp's includes (local only, not committed) all four gates
  passed, and the accept was made that way.

## Learned

- docs/symptoms/2026-11-12-0115: score every call site of an inline before writing it out; one site can be the reason.
- #533: `extern "C"` linkage is a source-level way to get no EH round a `new` under `/GX` (cl's `/EHsc` assumes a C
  function never throws), commented on the issue, not taken.

## Next

- The three-argument form's copy (420c40) is in the same run, so it may be a header inline too; nothing inlines it,
  and moving it would need Draw.h in Camera.h, so it was left out of line.
