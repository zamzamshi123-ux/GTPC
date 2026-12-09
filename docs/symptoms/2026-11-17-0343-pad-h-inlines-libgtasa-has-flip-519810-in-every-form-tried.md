# Pad.h inlines libGTASA has flip Camera.cpp's 519810 in every form tried

Family: classes

**Symptom:** libGTASA inlines `CPad::GetFunctionKeyJustDown(int)` into `CPad::EditCodesForControls` (Pad.cpp:4482), and
`CPad::EnableControlsCamera()` into `CCamera::CamControl` (Camera.cpp:9028, 10785); our Pad.h has neither, and our text
does the work by hand (`NewKeyState.kFunc[C] && !OldKeyState.kFunc[C]`, and Camera.cpp's file-local
`static inline void EnableControlsCamera(CPad *)` / `DisableControlsCamera(CPad *)`). Each form is exact in its own
function (`GetPad(0)->GetFunctionKeyJustDown(C)` with PC's body `NewKeyState.kFunc[n] && !OldKeyState.kFunc[n]`,
541490 matches, as Android's text has it), but the full build fails in every placement tried, on 2be6020b1:

| Pad.h change | flips |
| --- | --- |
| `GetFunctionKeyJustDown` in-class body after `GetTabJustDown` | 519810, 52f110, 5bccd0 |
| it as a bodyless declaration, inline body in Pad.cpp | 519810, 52f110, 55a210 |
| `DisableControlsCamera`/`EnableControlsCamera` in-class before `DisableControlsGarages`, Camera.cpp's statics gone | 519810, 5bccd0 |
| the two as bodyless declarations, inline bodies in Camera.cpp | 519810, 52f110, 55a210 (the same exe as row 2) |
| all three in-class | 519810, 52f110, 55a210 and one more byte group |

519810 is `CCam::Process_Cam_TwoPlayer_InCarAndShooting`, 52f110 `CControllerConfigManager::GetIsMouseButtonJustUp`,
55a210 is in Stats.cpp, 5bccd0 `CStreaming::ReadIniFile` (Init_overlay.cpp). Rows 2 and 4 are byte-identical builds, so
two bodyless declarations in Pad.h cost the same whichever they are.

**Try:** nothing here lands them: the flips are in other count-fragile functions, so the inlines' symbols need room
paid elsewhere (see the update below).

**Not tried:** `/FI` sweeps for the window of each; renaming an existing member is free (`LeftShockJustDown` to
libGTASA's `ShockButtonLJustDown` matched), so a rename doesn't move symbol numbers.

**Update (fsf, 2026-11-27):** all three landed in-class in Pad.h (#3029, +10 symbols), paid for by Camera.cpp's
mid-file includes moved to its top list, Android's train.h and CSprite2d's four libGTASA declarations
([11-17-1009](2026-11-17-1009-pad-h-inlines-cost-10-and-camera-cpps-top-includes-and-androids-train-h-pay-for-them.md)).
