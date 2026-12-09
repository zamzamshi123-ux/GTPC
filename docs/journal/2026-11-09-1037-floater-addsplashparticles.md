# 2026-11-09: cBuoyancy::AddSplashParticles (#276)

**Done:** `AddSplashParticles` (6c34e0) matches from Android's source, with three PC differences the asm shows: the
velocity cap is a global after `MellowNormal` (8d3388, 0.1) rather than Android's local `velCap`, so it's a file static
of that name; the splash and wake particle systems are the globals `pWatersplashFx` and `pWakeFx` (the asm's labels)
rather than `g_fx`'s members; and the particle count is `MAX(1, (int32)(vecLength * 2.0f))`. The crack patched its
first six bytes (`sub esp, 0E0h`), but they're cl's, so it's accepted, not equivalent. The componentwise
`CVector * CVector` is defined in Floater.cpp as Physical.cpp does, since adding it to Vector.h breaks Physical.cpp.

**Left:** sub_6c4130, sub_6C4170 and sub_6C4180, which nothing ties to this class.
