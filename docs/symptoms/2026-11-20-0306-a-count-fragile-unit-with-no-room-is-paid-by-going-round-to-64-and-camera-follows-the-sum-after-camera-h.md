# A count-fragile unit with no room is paid by going round to +64, and Camera follows the sum of what comes after Camera.h

Family: locals

**Symptom:** a real header move (an enum the DWARF puts in a class, in place of a .cpp's `#define`s) adds symbols
ahead of a count-fragile function that has almost no room. PedGroup.cpp's 5f8180 had -3..+2 ahead of TaskBasic.h
(#3499), and the vehicle light enum, Events.h's queue limits and `GROUP_COMMAND_*` stayed blocked on it after #3507,
with only about 23 real PedGroup-reaching declarations left to pay with.

**Try:** go round. The count matters mod 64 (period 64 in every window of
[11-15-0845](2026-11-15-0845-count-fragile-windows-on-ab0136e52-and-430050-is-one-of-them.md)), so pay the blocked unit up
to +64, not back to 0, and let each other unit the payment reaches land on another point of its own window. pay2
(#3528) did that: the three moves (+5, +6, +4) reach only PedGroup and the wide-window units (carctrl, Init_overlay,
EventHandler, train), so PedGroup's other ~49 could come from widely read headers, 80 symbols of libGTASA DWARF
declarations no libGTASA unit defines (Events.h 12, TaskManager.h 12, Pad.h 16, TaskTypes.h's `TASK_CATEGORY_*` 9,
VehicleModelInfo.h 8, text.h 6, font.h 5, PedGroup.h 3, PedIntelligence.h 3, ColPoint.h 3, EventGroup.h 2,
FileMgr.h 1). The units landed at PedGroup +64, Camera +64, AEPoliceScanner +39, Stats +44, ControllerConfig +28,
shopping +17 and AEPedSpeech +29, and every function of all eleven units matches. PedGroup.cpp now spells the commands
as Android does:

```diff
-#define GROUP_COMMAND_ATTACK 0
-#define GROUP_COMMAND_GATHER 2
...
-    case GROUP_COMMAND_ATTACK:
+    case CEventPlayerCommandToGroup::GROUP_COMMAND_ATTACK:
```

Camera.cpp's four fragile functions keep their bytes only at a few sums of what's added after Camera.h (its
`TheCamera`) and ahead of `gHandShaker`, not at a window of each place. With pads in TaskTypes.h (ahead of text.h, 0 to 63) and at the end of
script.h (after it, 0 to 8) on 2d82086de (`camgrid0.txt`), 18 of the 576 pairs kept all four functions, every one at a
sum of 63, 0, 1 or 6 mod 64 (6 at all 9 of its pairs, 1 at 4, 0 at 3, 63 at 2). Additions ahead of Camera.h
(Draw.h, AESoundManager.h) move `TheCamera` too and follow another rule, which is why `AE_SOUND_*` (AESoundManager.h,
+4 in all eleven units) is still blocked: AEPoliceScanner and Camera would need about +59..+61 more ahead of
`TheCamera` in every unit, and the real declarations there are Draw.h's `InitialiseFog` and a handful more. Candidates
pay2 dropped: `CRadar::SetRadarMarkerState` (libGTASA defines it, empty), `CTheScripts::m_nMenuIndex` (defined on
mobile), `CPlayerPed::PlayIdleAnimations` (PC has it as `CTaskSimplePlayerOnFoot::PlayIdleAnimations`). Paying itself
is [11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md).
