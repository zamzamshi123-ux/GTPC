# 2026-11-14: the three unpadded count-fragile functions, measured (solo81)

From main at 5eca68be6 (after #2502 and #2508), for the three functions solo80 (#2500) found flipping with header
declarations: `CControllerConfigManager::GetControllerSettingTextKeyBoard` (52fe10), `cHandlingDataMgr::LoadHandlingData`
(5bd830) and `CShopping::LoadStats` (49b6a0). Windows are in declarations ahead of the function, measured with
`try-func.py --flags /FI<N declarations>` (shift N + 1) and with N declarations inserted at a line of the file.

**What decides each** (docs/symptoms/2026-11-14-1955-*):

| function | deciding symbols | window before | after |
|---|---|---|---|
| LoadStats | its literals `"r"`, `"data\\shopping.dat"`, `"prices"` (23868-23870 on old main): fails only when the 63 -> 0 wrap splits them | 62 of 64 (fails at +2, +3) | unchanged (fails at +2 only on current main) |
| GetControllerSettingTextKeyBoard | the switch's ~35 literals against its constants (FEC_AST at 20 mod 64) | -8..+10, then every other count to +27 | unchanged: Android's order moves it by 256 |
| LoadHandlingData | `"rb"` (first seen in ValidateVersion) against `"DATA"`, `"HANDLING.CFG"`, `""` | -41..+4 | -42..+4 |

**Done:**
- ControllerConfig.cpp's 57 functions in the order of their DWARF decl_lines (ours followed the exe, which is the
  compiler's callees-first order). Neutral for 52fe10 (+256), and the build matches.
- ValidateVersion's `pGta3` local, which the DWARF has (Init_overlay.cpp:466) and ours had dropped: still matches, and
  moves `"rb"` 2 and `"DATA"` 1.

**Measured and not kept** (each flips something with no pad):
- ControllerConfig.cpp including `../win/win.h` (where Android has it) instead of its local copies of `JoyStruct`,
  `CJoySticks` and `psGlobalType`: +14 for 52fe10, which on current main fails (on 90fbe0281 it matched there with no
  room either side).
- AnimBlendAssociation.h's 14 declarations (the DWARF's `ClearFlag`, `GetFlags`, `SetFlags`, `GetSequence`,
  `GetNumNodes` of the static association; `CheckValidity`, `GetFlags`, `GetNumNodes`, `SetAnimId`, `SetAnimGrp`,
  `ClearCallback`, `GetCallbackFunction`, `HasNoFinishCallback`, `GetCallBackDataPtr` of the association): +19 for
  52fe10 and 5bd830. On current main 52fe10 now matches with them; 5bd830 doesn't, and Camera.cpp's
  ProcessArrestCamOne and Process_DW_HeliChaseCam flip.
- With them and hud.h's `sFilename` (the DWARF's, hud.h:10, used for Init_overlay.cpp's WeaponFilenames): all three
  functions match (5bd830 in a 49-count window, 5 down and 43 up, on 90fbe0281), but Camera.cpp's ProcessArrestCamOne
  and Process_DW_CamManCam flip. With win.h too, on 90fbe0281, 52fe10 sat mid-window (-5..+7).

**So:** AnimBlendAssociation.h's declarations no longer flip 52fe10, and with sFilename they don't flip 5bd830 either;
what stops them now is Camera.cpp's unpadded functions.

**Next:** Camera.cpp's windows for anim14 + sFilename (solo79/solo83's file); then those two land with
ControllerConfig's win.h include. Radar.cpp has its own copy of `sFilename` (const members) to drop when hud.h has it.
