# 2026-11-12: na14, GeneratePedCreationCoors and the inline IsSphereVisible

**Done.** No matches in this pull request: a mechanism found, written up, and a draft comment.

- `CPathFind::GeneratePedCreationCoors` (44e790, 800 bytes): the ebx/edi swap of `this` and pNode1 isn't decided by
  a colouring pass. The allocator log has `this` at 148 against pNode1's 210, with ebx scored 1300 for pNode1 by a
  one-register-left neighbour, but what makes the difference is upstream: the original copy-propagates Coors past the
  IsSphereVisible calls (x and y stay in edi and ebp, z is read from operator+'s temporary), so its GetCoors pointers
  are spilled and `this` and Region are reloaded after the inner loop. cl does that only when it can read the body of
  the three-argument `CCamera::IsSphereVisible`, which Android's Camera.h has as an inline and whose PC copy sits in
  carctrl.cpp's run of inline copies. With that header change the draft is 2 bytes off (two spill slots),
  `CStuckCarCheck::Process` (465680, na5's) matches, and ProcessCommands100To199 gets closer, but the full build flips
  `CCam::ProcessArrestCamOne`, which has no pad, so the change isn't in this pull request
  (docs/symptoms/2026-11-12-1651). The patch is described there; the draft's comment says what's left.
- `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0): cl 13 is 614 bytes off, from the dot product with
  TowardPlayerUnit onwards (the original sums z, x then y), and VC10 48 off Steam as du7 left it. Probing with stores
  ahead of it changed the whole function (3380+ bytes), so it isn't a small count lever. Left as it was.
- The other drafts in Control, Vehicles and Objects outside the claimed files and na5's and na9's leftovers, measured
  with /DNONMATCHING: CQuadBike::ProcessControl (6cdcc0) is 4 bytes but in zsrv's open #1890; the rest are 971 bytes
  or more (pickups 457410, pedpath 453690, roadblocks 4629e0, replay 45d760 and 45f380, Planes 6c94a0, Heli 6c7050,
  train 6f86a0).

**Decided.** A header change that flips a padless function is backed out, as the brief says, and reported.

**Next.** Make ProcessArrestCamOne take the count (a pad as CamManCam has, or a form that doesn't depend on TheText's
bucket), then the header change: 465680 can be accepted at once, and 44e790's spill-slot pair is what's left.
