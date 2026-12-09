# 2026-11-09: Three CCollision drafts as equivalent (#17)

**Done:** `IsThisVehicleSittingOnMe` (4152c0), `CheckPeds` (4154a0) and `TestLineOfSight` (417730) are recorded with
`--equivalent`. The crack moved all three (config/rewritten.csv), and their drafts' comments already said only loop padding
or base/index bytes differed. Source unchanged but for leaving `NONMATCHING`. The record added two alias rows, one for
`TestLineOfSight`'s static matrix guard; no existing row changed.

**Left:** the rest of #17's drafts, as before.
