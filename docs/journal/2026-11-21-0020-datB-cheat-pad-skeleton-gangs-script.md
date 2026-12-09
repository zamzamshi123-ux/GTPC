# 2026-11-21: datB, cheat.cpp's, Pad.cpp's and skeleton.cpp's `.bss`, Gangs.cpp's `.data`, script.cpp's `DbgFlag` (#2746)

**Done:** five files' sections are the original's and placed. data-map.py had called most of cheat.cpp's and Pad.cpp's
bytes `count`, but the unnamed labels there are elements of arrays and structs that the code reads at fixed offsets
(`CCheat::m_aCheatsActive[n]`, single keys of `CPad::NewKeyState`). Nothing new had to be declared for them.

| file | range | how |
|-|-|-|
| cheat.cpp | 969110-969194 (`.bss`) | Android's four definitions in its order |
| Pad.cpp | b72cb0-b73440 (`.bss`) | ten definitions; Android has seven of them |
| skeleton.cpp | c17038-c17040 (`.bss`) | Android's `Scene`, after `RsGlobal` |
| Gangs.cpp | 8d1344-8d1368 (`.data`) | Android's `gaGangColoursR/G/B` |
| script.cpp | 859cf8 (`.rdata`) | Android's `const Bool8 CTheScripts::DbgFlag = false;` |

- **cheat.cpp:** the original has `m_CheatString` (969110), `m_aCheatsActive` (969130), `m_bHasPlayerCheated`
  (96918c), then 4 bytes nothing reads (969190), then the header constants (969194).
  - With the precompiled header the plain globals come out in reverse order of first touch. cheat.h's inlines touch
    `m_aCheatsActive` first, so it comes after `m_CheatString`.
  - `m_bHasPlayerCheated` and the 4 bytes come after the plain globals, so they take a zero initialiser (class K,
    #3296). The 4 bytes are Android's `int CCheat::m_nLastScriptBypasstime` (libGTASA's cheat.h:197), now declared in
    cheat.h. That costs one symbol in carctrl.cpp, Init_overlay.cpp and Stats.cpp. Alone it keeps all three, but
    together with datA's #3640 (carctrl.h +2, gamelogic.h) Stats.cpp's CStats::ConstructStatLine (55a780) differs by 3
    bytes. Measured by top-of-file shifts on the merge, Stats' function matches at -8, -7, -5, -3, -2 and +1 to +3, and
    differs at -6, -4, -1, 0 and +4. carctrl.cpp's 430050 and Init_overlay.cpp's 5bd830 match from -3 to +3. So one
    more symbol in cheat.h pays it: libGTASA's `CCheat::GenerateCheatHashKeys()` (its cheat.h:324, also in Android's
    header), which no libGTASA unit defines and PC doesn't have, declared as #3499's payments are. Android's
    `m_bShowMappings` (cheat.h:199) would cost the same, but libGTASA defines it.
- **Pad.cpp:** Pad.h's inlines touch `NewKeyState`, `OldKeyState`, `m_bMapPadOneToPadTwo` and the two mouse states, in
  that order.
  - The plain globals are `TempKeyState`, `OldKeyState` and `NewKeyState`.
  - The four bools (`m_bMapPadOneToPadTwo` to `bSniperAllowMovement`, b73400-b73403) take `= false` (class K).
  - The three `CMouseControllerState`s (b73404-b73440) need no change. Their constructor, which Pad.cpp defines and
    which only stores zeros, folds, as user.cpp's did for dat10. That puts them with the zero-initialised statics, in
    definition order and ahead of the header constants, and gives no `.CRT$XCU` entry, as the original has none (its
    seven are the header constants and `Pads`).
- **script.cpp:** Android declares `DbgFlag` `const` (its script.h:623), and the original has it in `.rdata` after
  the header constants. script.h's declaration is `const` now, and the readers' aliases are renamed to
  `?DbgFlag@CTheScripts@@2EB`.

run-tool won't run `data-rows.py`, so the rows were grown by hand, as `--grow` does: the row moves to the section's
first symbol, the asm's labels go on the new base, the asm file goes, and config/link.txt loses the old start's entry.
Gangs.cpp's run was cut out of asm/data/008d1330_unk_8d1330.asm; that file keeps 8d1330-8d1344.

**Looked at and left:**
- **AEVehicleAudioEntity.cpp** (b6b98c-b6bac0): the `.bss` needs `s_DummyEngineSlots` (b6b9a0) defined. It also needs
  `AE_RAIN_ON_CAR_OFFSET` and `AE_TRAIN_ENGINE_MIN_VOLUME` moved, among the zero-initialised statics, to libGTASA's
  line order (5689 and 9190, ahead of `AE_LEARJET_THRUST_MAX_VOL` and `AE_RC_AIRCRAFT_MAX_VOL`). Two dwords nothing
  reads, b6b9e8 and b6b9f0, sit among those statics, and neither libGTASA nor Android has a name for them.
- **PedIntelligence.cpp's `.rdata`:** dat4's zero `const int`s (2026-11-19-2238). Nothing new on how the original got
  zeros there.
- **`GAME_AIR_RESISTANCE_MASS`** in handlingMgr.h: `count-windows.py --reads` lists every fragile unit, Camera.cpp's
  among them.
- **Main.cpp** (b72c28-b72c88): the original's order is Android's definitions reversed (`version_name`,
  `version_number`, `gHorZ`, `g_bUsingAnimViewer`), then 23 bytes nothing reads (Android's `SkipAllMPEGs` would be 4
  of them).
- **CustomPipelinesCommon.cpp, AEAudioHardwarePC.cpp's `EAX_GUIDS`, native.c's `Id`:** each section has unnamed
  values around the named ones.
