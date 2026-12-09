# CPed::KillPedWithCar is a draft, and the near-miss drafts stay as they were

PedFight.cpp's last named function in asm (#237, 5f0360, 4032 bytes), translated from Android's. This build's
differs from Android's in the knocked-up arm: three cases on the vehicle's forward z (below -0.2, above 0.1, else), the
heights summed as `pos + top * up` plus `rear * forward` or `front * forward`, the direction turned with `+= 2` and
`-= 4`; the side test uses `ABS` and the forward test `CMaths::Abs` (Android has them the other way round), the play
speed adds a double `1.0`, `nFreq` is `MIN(250.0f, ...)` and the train's speed is cut with `vecTrainMove * dot`. The
four scale statics (8d22a0-8d22ac, in that order: mass, offset, impact, bikes) are function statics with hand-written
aliases. The header additions it needs (`SetHitByCar`, `friend class CPed` in `CPedIntelligence`, two `ANIM_STD_SPINFORWARD`
values) and the file's new includes are under `#ifdef NONMATCHING`, as only the draft uses them.

It's 0x10c8 bytes against 0xfc0, mostly inlining: the original calls five small vector and `CMaths::Min` helpers that
this source inlines, and the logging compiler's scores put the original's choices at an `inlT` of about 26 (a symptom
file has the numbers). Their weights don't change when the function is cut down, so it's each site's shape that
differs; that's what to look at next, with the return for a falling ped, which the original lays out at the end.

Before that, the round's list of 4-7 byte drafts (GenerateAmbientPeds, ApplySpringCollisionAlt, ScanBigBuildingList,
LimitToMap, DrawWindow, CanPedJumpObstacle, MoveSearchLightBetweenTwoPoints, GetRoadBlockNodeInfo) got a few new tries
each (a folded `PI / 180.0f` and a copied `CVector` argument; the dot product parenthesised as `x + (y + z)` and the
other groupings; the scale first in LimitToMap's second test; `FromAdd` with the forward vector as a named reference,
a constructor and operator forms), none of which moved them, so their comments stand. None of them is in
config/rewritten.csv, so no Steam or VC10 comparison applies to them.
