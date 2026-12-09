# 2026-11-08: Camera.cpp, CCam part 3

**Done:** #26, stacked on #1151 (CCam part 2), with origin/main (#1023 among it) merged. Matched: `CCam::ClipBeta`'s
out-of-line copy (509c50), `GetBoatLook_L_R_HeightOffset` (509ca0), `GetWeaponFirstPersonOn` (509dc0),
`KeepTrackOfTheSpeed` (509df0), `FTrunc` (50a0a0), `VecTrunc` (50a120), `ProcessDWBustedCam1` (512ef0),
`Process_Cam_TwoPlayer_TestLOSs` (513220), `Process_Cam_TwoPlayer_CalcSource` (5132d0), `Get_TwoPlayer_AimVector`
(513e40), `GetLookOverShoulderPos` (515d80), `GetLookAlongGroundPos` (516010), `Process_1stPerson` (517ea0) and
`ProcessPedsDeadBaby` (519250). New drafts: `Process_Editor` (50f3f0) and `Process_Cam_TwoPlayer_Separate_Cars` (513510).

**Learned:** the placeholders between MakeAngleLessThan180 and GetVectorsReadyForRW, and those the two-player and arrest
cameras call, follow Android's file order and signatures, so they took Android's names. Android's float `FTrunc` with
`powf`/`modff` matched as it is (`*modff-and-powf-are-math-h-inlines-over-doubles*`). KeepTrackOfTheSpeed's declaration
in Camera.h broke EventHandler's fragile 4c27d4 until five more CCam declarations went in with it (added to the
existing symptom). Android's `== true` on Process_WheelCam and GetWaterLevel had to go, as in #105. PedsDeadBaby only
matched with the source-before-change copy passed as a temporary (`*a-copy-passed-as-a-temporary-frees-its-slot*`) and
Android's `MIN(fTimeOffset, 1000.0f)` written with the constant first.

**Decided:** where PC differs from Android in what the code does, the PC version is written and commented: PC tests the
cop alone and both lines of sight on the first shot only in ProcessDWBustedCam1, has a literal FOV there and a positive
tScale; PedsDeadBaby also starts `startTimeDWDeadCam` and clears `cameraRot`; Process_1stPerson scales the bike's side
vector by `scaleSideVec`. `ShockButtonLJustDown` is this repo's `LeftShockJustDown`; `RightShoulder2JustDown` went into
Pad.h as Android has it. New CCamera members at asm-proven offsets: `m_bJust_Switched` (0x2a), `m_bMoveCamToAvoidGeom`
(0x2d), `m_uiTimeLastChange` (0x6c), `m_fAvoidTheGeometryProbsTimer` (0x164); CCam's `m_fAlphaSpeedOverOneFrame` (0x40),
`m_fBetaSpeedOverOneFrame` (0x44) and `m_fFovSpeedOverOneFrame` (0x74).

**Next:** `Process_Rocket` (511b50) wasn't started: its input code is PC's own (mouse and SniperModeLookLeftRight, not
Android's touch), and it zeroes two PC-only statics Android has no names for. Process_Editor differs at TargetCoors'
copy (the original sinks the y and z stores to where three paths meet), Separate_Cars at two schedules and DotPr's term
order. Retrying PlaneSpotterCam's setl with other types and forms of the assignment changed nothing.
