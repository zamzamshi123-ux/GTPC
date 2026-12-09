# A bracketed sum inside Magnitude

Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.

Family: floats

**Symptom:** a matched function needs redundant parentheses round a lone `v.Magnitude()` call
(`float d = ((a - b).Magnitude());`), or a draft that calls Magnitude several times differs only in x87 scheduling
round the magnitudes' dead copies (CPhysical::ApplyFriction, 13 bytes); Android's text otherwise.

**Try:** Vector.h's `Magnitude()` with the squared length in parentheses inside the root,
`return CMaths::Sqrt((MagnitudeSqr()));`. That is what `CMaths::Sqrt(DotProduct(*this, *this))` gives with the
bracketed DotProduct (#1988), and compiles the same; written that way it has to be an out-of-class definition after
DotProduct, which adds a declaration and flips count-fragile functions (script10's CTaskComplexSeekEntity
instantiations, PedGroup, six 3-4 byte flips), so the header keeps the in-class form. With it Android's text matched in
CPickups::CreatePickupCoorsCloseToCoors (both the call brackets and two arithmetic ones went), CEscalator::Update (a
PC-only bracket went), CVehicle::ProcessBikeWheel (#1988's `(fBurstBikeTyreMod * -1.0f)` went) and the ApplyFriction
draft (all eight call brackets gone, matched). The bracket round the whole result, `(CMaths::Sqrt(...))`, is NOT the
same (pickups 6 bytes, TestLineSphere 78); nor are `sqrtf`, `sqrt` or the sum written out without the inner
parentheses. MagnitudeSqr's return bracketed as well (so every MagnitudeSqr call is bracketed) changes 9 matched
functions, LookForChatPartners by 440 bytes.

Where a function wanted a bracketed MagnitudeSqr (TestLineSphere's `(c.MagnitudeSqr()) + (s.MagnitudeSqr())`),
`DotProduct(c, c) + DotProduct(s, s)` matches: the bracketed DotProduct is the bracketed squared length.

Two functions take one more bracket than Android with it (FAKEMATCH #2011: DoDoomAiming's lone call, and
SetupSuspensionLines' `posn.z += (...)`), and ImproveNearClip still needs one: round any ONE of its three identical
`(*pSource - *pTarget).Magnitude()` calls it matches, round two it's 33 bytes off, round all three 7, so those brackets
work like a count (it shows in a later loop's DotProduct term order), not like the original's text.

Re-measured after merging main (2026-11-13): two functions main had matched with lone-call brackets only match WITHOUT
them under this Magnitude (CCam::Process_Cam_TwoPlayer_Separate_Cars 513510, FAKEMATCH #1855's DistApart bracket, 37
bytes off with it; CEscalator::AddThisOne 717970, FAKEMATCH #1989's three brackets plus SpriteSize's, 15 bytes off with
them). #2081's two written-out forms go back to `.Magnitude()`, and the CWeapon::DoTankDoomAiming draft (73d1e0, 10 bytes
off on main) matches unchanged. CCover::Update's draft (6997e0) goes from 6 to 13 bytes.
