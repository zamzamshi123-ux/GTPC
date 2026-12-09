# Under the real precompiled header, Camera.cpp is the binding count-fragile unit, and a header move it reads costs about 57

Family: locals

**Symptom:** a backed header change (an inline body into its class, a declaration where libGTASA's DWARF puts it)
adds a symbol or two ahead of the count-fragile functions, and try-func shows Camera.cpp's 51a740 or 51b850 differing,
often with Stats' 55a780 or ControllerConfig's 52fe10. The window tables from before the real precompiled header
(#3573), such as [11-20-0735](2026-11-20-0735-under-the-real-precompiled-header-updatecarai-has-no-window-and-requesttxd-inlines.md)'s
Camera -20..-18, no longer say how much room there is.

**Try:** read pay6's fresh table (#3584, measured on d77c29aaa with `extern int` pads 0-63 at the top of each unit,
ahead of the precompiled header, through `try-func --flags /FI`; tables in `enum/pay6/windows-*.txt`). Each unit's joint
window, as room from 0:

| unit | keeps at (shift mod 64) | room |
|-|-|-|
| Camera.cpp (518500, 51a740, 51b120, 51b850) | 63, 0, 1 only | -1..+1 |
| PedGroup.cpp 5f8180 | 63, 0-4 | -1..+4 |
| Stats.cpp 55a780 | 0, 2, 3, 5, 7, ... 59-63 | -5..0 |
| ControllerConfig.cpp 52fe10 | 0, 1, 6-8, ... | 0..+1 |
| Init_overlay.cpp 5bd830 | 0-42, 44, 58-63 | -6..+42 |
| carctrl.cpp 430050 | 0-12, 15-19, 22-24, 31-63 | -33..+12 |
| EventHandler.cpp 4c2610 | all but 29-37 | -26..+28 |
| AEPoliceScannerAudioEntity.cpp (4e6c30, 4e6f60) | 0, 2-15, 24-31, 47-63 | -17..0 |
| StencilShadows.cpp 710d50 | 0-15, 30-40, 55-63 | -9..+15 |
| shopping, train, AEPedSpeech, carai (UpdateCarAI) | all but one or two | wide |

Camera.cpp is the one that binds: three points, all four functions together. pay6 used one of them for
`CTaskSimpleFight::GetBaseAttackRange` (its body into TaskAttack.h's class, where the DWARF declares it at :197; +1
symbol in the units that read TaskAttack.h, every fragile function kept). That left Camera at 62, 63, 0, with no room
upward. The four moves still blocked all fail on Camera:

- `CWorld::GetMovingEntityPtrList` into World.h (+1): 51a740 and Stats' 55a780 differ;
- `CWeaponInfo::GetAnim2FireTime` into WeaponInfo.h (+2 in every fragile unit): 51a740 and ControllerConfig's 52fe10;
- `CDoor::RetAxes` into door.h (+2) and `CVehicle::GetVehicleUpgradeArray` into Vehicle.h (+2): 51a740;
- World.h, door.h and Vehicle.h together: only 51b850 (Stats lands on +5, PedGroup on +4).

Swept with pads at World.h's place and at TaskAttack.h's (after TheText), all four Camera functions come back only at
+57..+59 more symbols, the next turn of the period of 64
([11-20-0306](2026-11-20-0306-a-count-fragile-unit-with-no-room-is-paid-by-going-round-to-64-and-camera-follows-the-sum-after-camera-h.md)).
So any header move that Camera.cpp reads ahead of its keys costs about 57 symbols of payment
([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md)).
Outside the precompiled header only about 28 DWARF-only declarations were left that Camera reads (TaskAttack.h 7,
World.h's IsPointInWorld 3, Frontend.h 3, ModelInfo.h 3, and ones and twos in Weapon.h, Pad.h, PostEffects.h, Entity.h,
TaskPlayer.h, ColModel.h, Game.h and WeaponInfo.h). A uniform +57 inside the precompiled header would fit every unit's
window, but those headers are pchplace's (#3382). Before paying, measure again on current main
([11-20-1052](2026-11-20-1052-re-measure-a-blocked-payments-cost-on-current-main-before-paying-it.md)).
Since crJ (#3596), Camera.cpp's DWARF-backed unused locals have moved its keys, and a top-of-file shift keeps all four
fragile functions from 0 to +10
([11-20-1313](2026-11-20-1313-an-unused-local-moves-a-later-functions-bytes-through-a-key-its-file-declares-after-it.md));
this file's Camera window and the 57 are from before that, and #3593 has since changed PostEffects.h's count.

**Re-measured (pay8, #3676, on 35ede40f5 with crO's cwbase, cwprobe and cwpredict,
[11-21-0444](2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md)):**
the cost still holds, and the binding function is now `ProcessArrestCamOne` (518500). Its keys are the `"BUSTED"`
literal, `TheText` (text.h:108) and `TheCamera` (camera.h:1073). The last two are declared inside the precompiled
header's stream, so every header that the four blocked moves edit comes after them, and moves "BUSTED" alone. With a
symbol added there, all four Camera functions keep only at a total of +54..+63 (+49 is UNKNOWN). So
`GetMovingEntityPtrList` (World.h, +1) needs +53..+62 more, and `GetAnim2FireTime`, `RetAxes` and
`GetVehicleUpgradeArray` (+2 each) need +52..+61. The DWARF-only declarations Camera reads add up to about 41, which
isn't enough, so #2103's four moves stay blocked. World.h, WeaponInfo.h and Vehicle.h also break PedGroup's 5f8180.
Moving the other way doesn't help either: #3622's three Camera.cpp definitions at Android's place (+14 after
`gHandShaker`) leave 51a740 differing for every header payment of 0..57 (pay8's grid in
`~/.cache/gtasa-pc/enum/pay8/cam3622-grid.txt`).

**Corrected (crR, #3685):** `TheText` and `TheCamera` aren't declared in the precompiled header's stream. Camera.cpp
reads them from its own includes (Camera.h, its first, and text.h, its line 54 on dcbe32250), and the four functions also keep at
+49 ([11-21-0720](2026-11-21-0720-camera-cpps-keys-are-all-in-its-own-include-stream-and-its-functions-keep-at-49-and-54-to-63-so-boat-h-pays-for-header-moves.md)).
#2103's four moves have since landed (#3685, #3693).

**Frontend.h's member splits (pay13, #3812).** A placeholder split into the DWARF's members costs one symbol a member
in every unit that reads the header ahead of its keys, and for Frontend.h that's Camera.cpp (its own include at :81),
ControllerConfig.cpp (:9) and Init_overlay.cpp (:16). On 72de218b6 pay13 measured, with cwbase key deltas and
try-func:

- CMenuManager's `_pad9c` as `gpJpgTex`, `m_bStartUpFrontEndRequestedForPads`, `ScreenXOffset` and `ScreenYOffset`
  (the DWARF's Frontend.h:371-375, PC at mobile's offsets +0x3c; Frontend.h:218-221 now): +3 in all three. Landed;
- `_pad09` as its five gallery members: +4, and +7 with `_pad9c`, which breaks Camera's 51a740. Only one of the two
  fits, and `_pad9c` was the smaller;
- the DWARF's `ChangeLanguage(int8)` declaration (its Frontend.h:319): +2 everywhere, and with `_pad9c`
  Camera's +5 fails try-func.

So Camera binds Frontend.h too. After #3812 it has no upward room (-11..+0), ControllerConfig -3..+9 and Init_overlay
-19..+29, and no backed Camera payment for `_pad09` or `ChangeLanguage` was found (Camera.cpp's PC-only includes at
:80-90 are needed). A split
in a header Camera doesn't read binds elsewhere: CAutoPilot's `_pad52` as `ConstrainAreaMinX..MaxY` (+3,
autopilot.h:178 (at fe4814f6f)) breaks PedGroup's 5f8180 and keeps every other fragile unit. Init_overlay's room after #3812 rests
on a payment that isn't backed for PC
([11-22-1527](2026-11-22-1527-androids-rwmbr-renderware-includes-are-mobiles-source-build-so-theyre-no-backed-count-payment-for-pc.md)).
