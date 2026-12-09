# Nine drafts closed in Pad.cpp, IKChain.cpp and PedGroup.cpp

**Done:** `report.py`'s `draft_scores` listed the 0.95+ game drafts; of the small ones, these matched:
- Pad.cpp (#38): `AimWeaponLeftRight`, `AimWeaponUpDown` (float locals for the two fabs), `LookAroundLeftRight`
  (`ABS`), `LookAroundUpDown` (`ABS` twice), `SniperModeLookLeftRight`, `SniperModeLookUpDown` (an int ternary).
  `bSniperAllowMovement` and `bSniperAimWithRightStick` came out of Pad.h's `#ifdef NONMATCHING`.
- IKChain.cpp (#247): `CanAccept` (separate early-return ifs), `CanAcceptLookAt` (`IsLooking` in the `if`/`return true`
  form, which keeps `IsLooking` matching).
- PedGroup.cpp (#56): `CPedGroups::Process`, with `CTheScripts::IsPlayerOnAMission` returning `bool8` as Android's does.

**Learned:** the three symptom files of this time. Pad.h's two statics flip Stats.cpp's #1259 pad
(`FindCriminalRatingString`, 3 bytes); with one `struct Dn;` fewer it matched again. The pad is left for the maintainer.

**Left:** `ResetAverageWeapon` (GetWeapon scores 79 against 74 there, and `inline` doesn't change it), `IKChainManager_c::LookAt`
(register choice), `LoadCarGenerator`, `GenerateAmbientPeds`, `ApplySpringDampening`, `RemoveFallenPeds`, `DrawWindow`,
`RenderLineWithClipping`, `DisplayGridMenu` (scheduling), `IsApproachable` (operand order), `CQuadBike::ProcessControlInputs`
(its comment has what a literal does), `ProcessAnimGroups` (lea base and index), `D3D9GetTransScaleVector` (its caller is a draft).
