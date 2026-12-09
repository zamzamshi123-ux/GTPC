# 2026-11-08: script4.cpp's two switches

**Done:** #66's `CRunningScript::ProcessCommands800To899` (481300, 9 KB) and `ProcessCommands900To999` (483bd0, 7 KB)
match, from Android's `Code/Control/script4.cpp`. Three no-op `(float)` casts (FAKEMATCH #1103) and #900's unsigned
character compares in 911 and 932 are the workarounds.

**Learned (PC against Android):**

- 830 (DISPLAY_TEXT) has no line limit, label checks or aspect correction; 909 and 910 scale by
  `RsGlobal.screenWidth * (1.0f / 640.0f)` and `screenHeight * (1.0f / 448.0f)` and 909 has no rhythm-sprite test;
  932 only sets the script's name; 984 and 985 use `FrontEndMenuManager`'s bytes at 0x5f and 0x5c; 997 and 998 call
  PC's four-argument `SetHelpMessage` with no mobile hooks; 952 isn't handled (default).
- Many small inlines are called out of line in both switches, with no header change: `GetHeading`, `SetHeading`,
  `SetPosition`, `SetMoveSpeed`, `SetTurnSpeed`, `SetStayInSamePlaceFlag` (its copy at 481090 is script4.cpp's),
  `CPedType::IsFemaleType`, `CVector::Magnitude` (only in 950; 867 inlines it), `CRGBA::operator=` (909/910 only), and
  `AddToInvisibilitySwapArray` is inlined for `true` and called for `false` in 867.
- 816 and 817 go through a `CPlayerInfo *` (`setne` into `[eax + 0x14c]`); 965's vehicle `new`s each get an unwind state.

**Decided:** labels that failed the name check were renamed to their Itanium names across `asm/` and `config/`:
`CPed__setMaintainPositionWhenAttacked`, `CGarages__FindIndexByName`, `CPed__CanSeePed`, `CObject__isDamaged`,
`CPhysical__setSpeed`, `CPhysical__setSomething` (the last two as #1070 does), `_isPedTypeFemale`, `__createSphere` and
`_textures` (`CTheScripts::ScriptSprites`). `autopilot.h`'s `SetMission` is #1070's, copied exactly.

**Next:** #1103's casts; script4.cpp's two loop-padding drafts stay as they were.
