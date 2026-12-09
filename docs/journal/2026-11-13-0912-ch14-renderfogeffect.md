# 2026-11-13: CPointLights::RenderFogEffect matches (ch14)

**Done** (#297, Game/Renderer/PointLights.cpp): `CPointLights::RenderFogEffect` (7002d0, 2320 bytes) matches. It
was 76 bytes off, every one a stack offset.

**Learned:** `frame-model.py original` put each local at its offset in the original, and the table had two shapes
in it (docs/symptoms/2026-11-13-0912-a-local-in-two-slots-is-two-variables-and-two-locals-in-one-slot-can-be-one.md):
`X`, `Y` and `Index` were each at two offsets, one per loop nest, so each nest declares its own (46 bytes left);
and `DiffX`/`DiffX2` and `DiffY`/`DiffY2` were each at one offset, so the second differences go back into `DiffX`
and `DiffY` (matches). Not needed: Android's `DotP2`, and any order of the sums.

**Decided:** no FAKEMATCH tags. Both changes are what the frame shows (two variables where the offsets are two, one
where it's one), and PC's function is an older version than Android's in other ways too. The PR says where it
differs from Android's source: Android declares `X`, `Y` and `Index` once at the top and has `DiffX2`/`DiffY2`.

**Next:** `CPlayerPed::FindWeaponLockOnTarget` (60dc50), the last draft of the job.
