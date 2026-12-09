# Large game drafts (gpl)

Pass over the game drafts (cl 13) over 1500 bytes scoring 0.97 or more on `draft-scores.py`, closest first, skipping
units with open PRs (Vehicle.cpp, carctrl.cpp, train.cpp) and count-fragile functions.

Matched:

- `CCam::Process_Cam_TwoPlayer_Separate_Cars` (513510): the focus rate the original reads from `.data` (unk_8cccb4) as
  a function-local static, and the time step times it taken into `TimeS` ahead of the two arms. That fixed DotPr's
  term order; its two DotProduct brackets weren't needed any more (dropped). DistApart's Magnitude() keeps its lone-call
  brackets (FAKEMATCH #1855).
- `CColourSet::Interpolate` (55f870): brackets round the products in InterpValInt's and InterpValFloat's returns.
  CalcColoursForPoint (draft) goes from 120 to 124 differing instructions with it.

Closer: `CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530) reaches the original's size without valued-local
probes with `CVector2D vec2dStickVector; vec2dStickVector = CVector2D(fStickX, fStickY);` (1152 bytes off to 16).

No change, notes added to their comments: Process_DW_HeliChaseCam (51a740: 2 bytes before #1988, 6 after, with no
change in this file), Process_Cam_TwoPlayer_InCarAndShooting (519810), PreRenderAfterTest (5e65a0),
FxEmitterBP_c::Render (4a2c40), SetBreakInfo (59d7f0), PrintMap (575130). Looked at without new ideas:
AdditionalOptionInput, ApplyFriction, RenderHeatHaze, FireInstantHitFromCar, CarWindscreenShatters, CRope::Update,
DrawEntityBlip (its one difference is outside the SecuROM-patched bytes, so not dual).

`nd.py` in `/home/owner/.cache/gtasa-pc/helpers/gpl/` also folds absolute `[addr]` operands with relocation addends
(`[0x31]`, `[4]`) that the c6 copy counts as differences; `var.py` there (ND=1) reports compile errors instead of
scoring them 0.
