# 2026-11-14: solo60, PreRender's skid flag test and FlyingControl's line table

**Done**
- `CAutomobile::PreRender` (6aab50): line-diff had a row of libGTASA's that our text gives none for (7345, the `||` of
  the front wheels' skid flag test). r15c gives that row for `bDoFrontSkidSmoke == false` and for Android's `&&
  bDoFrontSkidSmoke`, and not for `&& !bDoFrontSkidSmoke`. Android's polarity contradicts the location list's `=0`
  before `=1`, which the draft's comment cites, so the test is `== false`. Same bytes (438 masked). line-diff
  similarity is 0.987 -> 0.998, and what's left is spacing and mobile code (MobileSettings in case 420 and the
  model test).
- `CVehicle::FlyingControl` (6d85f0): line-diff can't compile our text in Android's file, as mobile's CPad getters
  take arguments (GetSteeringUpDown, GetCarGunUpDown, GetLookLeft/Right). A prelude can't change those signatures,
  so it wasn't compared. Not changed.

**Next**
- FlyingControl needs a line-diff text that calls mobile's CPad signatures, or a prelude mechanism for members.
