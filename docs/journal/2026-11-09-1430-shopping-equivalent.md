# 2026-11-09: Three CShopping drafts as equivalent (#71)

**Done:** `CShopping::FindSection`, `CShopping::GetNextSection` and `IsValidModForVehicle` are recorded with
`--equivalent`. They differed only in a 2-byte `lea ecx, [ecx]` padding, a `shr ebp, 0` that does nothing, and `38 c1`
for cl's `3a c8`, in functions the crack moved. Source unchanged but for leaving `NONMATCHING` and the comments.

**Learned:** `--equivalent` takes a `shr reg, 0` the crack inserted as padding.

**Left:** `GetExtraInfo` and `LoadStats` (real register and slot differences) and the rest of #71, as before.
