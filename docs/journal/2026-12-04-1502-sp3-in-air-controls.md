# 2026-12-04: in-air controls: the mouse turns an airborne car only with Steer with Mouse, and the jetpack hovers on the keyboard (GTA_FIXES, from SilentPatch, sp3, #5007)

**Done.** Two of SilentPatch's control fixes, rewritten as plain source under `GTA_FIXES` (SilentPatch for GTA SA, MIT,
by Silent, used with his permission): "mouse rotates an airborne car only with the Steer with Mouse option enabled"
and "hovering with a jetpack is now possible using the keyboard controls by holding the next/previous weapon buttons
simultaneously".

**Cause, in our source.**
- *Airborne cars.* `CAutomobile::ProcessAI` and `CQuadBike::ProcessAI` let the mouse rotate a car (and a quad) in the
  air when the sticks are idle, but test `CCamera::m_bUseMouse3rdPerson`, the mouse camera's setting, not the
  steering option. With Steer with Mouse off, moving the mouse to look around during a jump rotated the car. On the
  ground, `CAutomobile::ProcessControlInputs` tests `CVehicle::m_bEnableMouseSteering` for the same thing. SilentPatch
  points the two tests' loads (6b4ec0, 6ce827) at `m_bEnableMouseSteering`.
- *Jetpack hover.* `CTaskSimpleJetPack::ProcessControlInput` hovers (`m_nThrustStop = 1`) when the pad's look behind
  (both shoulder 2 buttons) is held, but only in the branch for no mouse camera: with the mouse camera, being in the
  air always took the branch before it, so keyboard players could never hover. SilentPatch tests look behind at the
  start of the mouse branch (67ed2d) and goes to the hover branch when it's held.

**The change.** Under `#if defined(GTA_FIXES)`: the two in-air mouse tests use `CVehicle::m_bEnableMouseSteering`;
the jetpack's mouse branch also needs `!pPad->GetLookBehindForCar()`, so holding it reaches the hover branch.

**Checked** by reading only: the tests and the original's bytes at the addresses above. Mouse and keyboard input isn't
driven by the headless scene, so neither was played.

**Next.** #5007's list: the other control items.
