# 2026-11-14: the held DWARF declarations against the seven count-fragile functions (solo86)

For #2103 and #26. This entry measures the DWARF-backed changes that solo79, solo81 and solo83 held back, against every
count-fragile function. It starts on 5eca68be6 and is re-measured on bb0cf1269 (after #2520's `GetPosition` and #2511's
ColPoint.h members). The functions are Camera.cpp's ProcessArrestCamOne (518500), Process_DW_HeliChaseCam (51a740) and
Process_DW_CamManCam (51b120), with LoadHandlingData (5bd830), GetControllerSettingTextKeyBoard (52fe10),
CShopping::LoadStats (49b6a0) and PedGroup's AllocateDefaultTasks (5f8180). **Nothing landed:** every change flips at
least one of them, and no DWARF-backed combination keeps them all.

**Windows on bb0cf1269**, as uniform shifts (`try-func.py --flags /FI<N>`, shift N + 1, 0 = main):

| function | matches at shifts |
|---|---|
| 5f8180 | 0 and 64 only: `CTaskComplexSequence`'s constructor has to sit at exactly 7 mod 64 |
| 5bd830 | 0, 2-4, 6, 22-64 |
| 52fe10 | 0, 2-10, the odd ones 13-25, 27-39, 44-45, 50-52, 56-64 |
| 49b6a0 | all but 2 |
| Camera's three | TheText 53, gHandShaker 38, gHCM 13, BUSTED 12. Joint map in docs/symptoms/2026-11-14-2140-* |

**Each held change alone**: its delta, then what flips.

| change | delta | flips |
|---|---|---|
| AnimBlendAssociation.h's 14 declarations | +19 (Camera) | 5f8180, 5bd830, Arrest (T 8, B 31), Heli (H 32) |
| hud.h's `sFilename` (`typedef struct sFilename {...} sFilename;` at hud.h:116-120, between the HUD enum and `DRAW_FADE_STATE` as the DWARF has it) and WeaponFilenames as `sFilename[]` | +9 | 5bd830 (it needs 13 more symbols in Init_overlay.cpp, or 5 fewer) and Heli (H 22) |
| CCam's bump statics out of `#ifdef NONMATCHING` and `PED_MAX_ZOOM_IN`/`OUT` (two anonymous enums, Camera.h:170-171) | +10 | 5f8180, 5bd830, Arrest (T 63), Heli |
| ControllerConfig.cpp including `../win/win.h` (Android's place, after messages.h) | +43 at font.h, +14 at 52fe10 | 52fe10 (on even shifts there; one more or one fewer symbol matches) |

For Heli under `sFilename`: moving the top block's five `DrunkRotation` ... `AvoidTheWallsFractionSpeed` declarations from
ahead of `gHCM` to just behind it puts H at 17. All three Camera functions then match (checked), with T at 62, one short of
63. That still leaves 5bd830.

**Combinations:** CamMan needs a header delta of -17..+25 mod 64 (S at 21-63), so no two of anim14, `sFilename` and the
bump statics can go in together except `sFilename` with the statics (+19). That one puts T at 8, where Arrest and Heli
leave only H = 1 with B = 0. 5f8180 fails at every delta but 0 mod 64, which rules out anim14 and the bump statics,
alone or together (+29). The only combination 5bd830 takes with `sFilename` is with anim14 (+28), as solo81 found, and
that one fails 5f8180 and CamMan (S 2).

**Levers looked at:**
- The DWARF's file list for Camera.cpp's unit isn't the include order: clang lists files as their DIEs are first
  emitted (Camera.h, Pad.h, dma.h, ..., Ped.h, ...). So text.h's position against the other headers isn't DWARF-backed,
  and Camera.cpp's include order stays as it is.
- Hoisting the top block's initialised declarations (`fRangePlayerRadius`, `HELI_CAM_*`, `ZOOM_*`, `Zm*`, +22 at most)
  only moves gHCM and BUSTED. No held change needs that direction.
- ControllerConfig's win.h needs one symbol more or fewer. The DWARF has `CJoySticks::ClearJoyInfo` defined in osw.cpp
  (osw.cpp:315), not inline in win.h. Declaring it only, in win.h, doesn't change 52fe10's parity. Its out-of-line copy
  (744dd0) sits with osw.obj's header copies, so moving the body is #2498's ground, not tried.

**Next:** 5f8180 is the narrowest window left (one count in 64). anim14 and the bump statics need a DWARF-backed
offset between AnimBlendAssociation.h / Camera.h and `CTaskComplexSequence`'s constructor in PedGroup.cpp's headers, of
-19 / -10 / -29 mod 64. `sFilename` needs Init_overlay.cpp to gain 13 or more symbols, or lose 5 or more, ahead of
LoadHandlingData's literals.
